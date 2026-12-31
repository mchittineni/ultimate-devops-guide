"""Tests for the index, knowledge-graph and quiz-feed generators.

The rendering tests use small in-memory fixtures; the last class runs each generator's
``--check`` mode against the real repository, so CI fails if committed output drifts.
"""

from __future__ import annotations

import contextlib
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import ClassVar
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = REPO_ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

import regenerate_all

from build_knowledge_graph import embed_json, render_html
from generate_indexes import grouped_topics, render_badges, render_headline
from lib_content import Question, Topic, load_topics, parse_frontmatter
from shuffle_quiz_options import shuffle_options
from validate_content import (
    CODE_SPAN_RE,
    LINK_RE,
    anchors,
    check_questions,
    check_quiz_balance,
    link_problem,
    manifest_problems,
    missing_site_links,
    quiz_balance,
    section_problems,
    slugify,
)


def make_topics() -> list[Topic]:
    topic = Topic(directory="kubernetes", title="Kubernetes", order=1)
    for n, level in enumerate(("Beginner", "Intermediate", "Advanced"), start=1):
        topic.questions.append(
            Question(
                path=REPO_ROOT / "kubernetes" / f"q{n}.md",
                slug=f"q{n}",
                title=f"Q{n}",
                id=n,
                category="Kubernetes",
                difficulty=level,
            )
        )
    return [topic]


class SlugifyTests(unittest.TestCase):
    def test_contributing_rules(self):
        self.assertEqual(slugify("What is Kubernetes?"), "what-is-kubernetes")
        self.assertEqual(slugify("CI & CD"), "ci-and-cd")
        self.assertEqual(slugify("  Docker -- vs  Podman!  "), "docker-vs-podman")


class ManifestTests(unittest.TestCase):
    INCOMPLETE = "```yaml\nkind: Deployment\nspec:\n  template:\n    spec: {}\n```\n"

    def test_missing_selector_is_reported(self):
        self.assertEqual(len(manifest_problems(self.INCOMPLETE)), 1)
        self.assertIn("spec.selector", manifest_problems(self.INCOMPLETE)[0])

    def test_complete_manifest_passes(self):
        complete = self.INCOMPLETE.replace("  template:", "  selector: {}\n  template:")
        self.assertEqual(manifest_problems(complete), [])

    def test_marked_excerpt_is_skipped(self):
        excerpt = self.INCOMPLETE.replace("kind:", "# excerpt: selector omitted\nkind:")
        self.assertEqual(manifest_problems(excerpt), [])


class SiteLinkTests(unittest.TestCase):
    SITE = "https://mchittineni.github.io/ultimate-devops-guide/"
    ENGLISH = f"[Graph]({SITE}) and [Quiz]({SITE}practice/), again: [quiz]({SITE}practice/). [Docs](./docs/x.md)"

    def test_same_links_in_other_words_pass(self):
        page = f"[Cuestionario]({self.SITE}practice/) · [Grafo]({self.SITE}) · [Extra]({self.SITE}more/)"
        self.assertEqual(missing_site_links(self.ENGLISH, page), [])

    def test_missing_link_is_reported_once(self):
        self.assertEqual(missing_site_links(self.ENGLISH, f"[Grafo]({self.SITE})"), [f"{self.SITE}practice/"])

    def test_a_longer_address_does_not_count(self):
        self.assertEqual(missing_site_links(self.ENGLISH, f"[Quiz]({self.SITE}practice/)"), [self.SITE])


def make_quiz_topics(answers: list[int], options: list[str], explanation: str = "") -> list[Topic]:
    topic = Topic(directory="kubernetes", title="Kubernetes", order=1)
    for n, answer in enumerate(answers, start=1):
        path = REPO_ROOT / "kubernetes" / f"q{n}.md"
        question = Question(path=path, slug=f"q{n}", title=f"Q{n}", id=n, category="Kubernetes", difficulty="Beginner")
        question.quiz = {"options": options, "answer": str(answer), "explanation": explanation}
        topic.questions.append(question)
    return [topic]


class QuizBalanceTests(unittest.TestCase):
    EVEN: ClassVar[list[str]] = ["aaaa", "bbbb", "cccc", "dddd"]

    def problems(self, *args) -> list[str]:
        errors: list[str] = []
        check_quiz_balance(make_quiz_topics(*args), errors)
        return errors

    def test_even_positions_pass(self):
        self.assertEqual(self.problems([1, 2, 3, 4] * 10, self.EVEN), [])

    def test_one_dominant_position_fails(self):
        errors = self.problems([2] * 37 + [1, 3, 4], self.EVEN)
        self.assertEqual(len(errors), 1)
        self.assertIn("option 2 is correct in 92%", errors[0])

    def test_longest_option_is_counted_only_when_unique(self):
        self.assertEqual(quiz_balance(make_quiz_topics([1, 2], ["long one", "b", "c"]))[2], 1)
        self.assertEqual(quiz_balance(make_quiz_topics([1], self.EVEN))[2], 0)

    def test_explanation_must_not_name_a_position(self):
        self.assertEqual(len(self.problems([1], self.EVEN, "Option 2 is right because it is scoped.")), 1)
        self.assertEqual(self.problems([1], self.EVEN, "There is an option for this in 2 tools."), [])


class ShuffleTests(unittest.TestCase):
    TEXT = (
        '---\ntitle: "T"\nquiz:\n  options:\n    - "right"\n    - "x"\n    - "y"\n    - "z"\n'
        '  answer: 1\n  explanation: "why"\n---\n\n# T\n\n  answer: 1\n'
    )

    def test_answer_still_points_at_the_correct_option(self):
        for question_id in range(20):
            updated = shuffle_options(self.TEXT, question_id)
            quiz = parse_frontmatter(updated)[0]["quiz"]
            self.assertEqual(quiz["options"][int(quiz["answer"]) - 1], "right")
            self.assertEqual(sorted(quiz["options"]), ["right", "x", "y", "z"])
            self.assertTrue(updated.endswith("# T\n\n  answer: 1\n"))

    def test_second_run_changes_nothing(self):
        once = shuffle_options(self.TEXT, 7)
        self.assertEqual(shuffle_options(once, 7), once)


class IndexRenderingTests(unittest.TestCase):
    def test_headline_uses_live_counts(self):
        self.assertIn("**3 questions across 1 topics", render_headline(make_topics()))

    def test_badges_use_live_counts(self):
        badges = render_badges(make_topics())
        self.assertIn("questions-3-blue", badges)
        self.assertIn("topics-1-blueviolet", badges)
        self.assertIn("🟢%201%20·%20🟡%201%20·%20🔴%201", badges)


class KnowledgeGraphRenderingTests(unittest.TestCase):
    GRAPH: ClassVar[dict] = {
        "nodes": [
            {"id": "topic:k8s", "type": "topic", "label": "Kubernetes"},
            {"id": "q:1", "type": "question", "label": "Why </script><b>?"},
            {"id": "q:2", "type": "question", "label": "Tom & Jerry"},
        ],
        "links": [],
    }

    @unittest.skipUnless(shutil.which("node"), "Node.js runs the generated graph search")
    def test_graph_search_matches_aliases_and_terms_across_fields(self):
        nodes = [
            {"id": "a", "label": "Kubernetes", "tags": ["argo-cd", "infrastructure-as-code"]},
            {"id": "b", "label": "CI/CD", "category": "K8s", "tags": "otel"},
        ]
        html = render_html({"nodes": nodes, "links": []})
        start = html.index("function normalizeSearch(")
        end = html.index("let activeTerms", start)
        script = "const gData = " + json.dumps({"nodes": nodes}) + ";\n" + html[start:end]
        script += """
            const assert = require('node:assert/strict');
            function matches(query) {
              const terms = normalizeSearch(query).split(' ');
              return gData.nodes.filter(node => nodeMatchesQuery(node, terms)).map(node => node.id);
            }
            assert.deepEqual(matches('K8s'), ['a', 'b']);
            assert.deepEqual(matches('kubernetes'), ['a', 'b']);
            assert.deepEqual(matches('argo   CD'), matches('argocd'));
            assert.deepEqual(matches('argocd k8s'), ['a']);
            assert.deepEqual(matches('infrastructure as code'), ['a']);
            assert.deepEqual(matches('infrastructure-as-code'), ['a']);
            assert.deepEqual(matches('opentelemetry cicd'), ['b']);
            assert.deepEqual(matches('k8s unknown'), []);
        """
        subprocess.run(["node", "-e", script], check=True)

    def test_embedded_json_cannot_break_out_of_script(self):
        text = embed_json(self.GRAPH)
        self.assertNotIn("</script>", text)
        self.assertNotIn("<", text)
        self.assertEqual(json.loads(text), self.GRAPH)

    def test_html_reports_live_counts_and_has_no_unfilled_fields(self):
        html = render_html(self.GRAPH)
        self.assertIn("linking 2 DevOps interview questions", html)
        self.assertIn("TOPICS: <strong>1</strong>", html)
        self.assertIn('<meta name="description" content="Interactive 3D map of 2', html)
        self.assertIsNone(re.search(r"\{(question_count|topic_count|description|site_url|graph_json)\}", html))

    def test_page_has_accessibility_and_fallback_hooks(self):
        html = render_html(self.GRAPH)
        self.assertIn('<html lang="en">', html)
        self.assertIn('aria-label="Filter questions or topics"', html)
        self.assertIn('id="info-card" tabindex="-1" role="region" aria-labelledby="card-title"', html)
        self.assertIn('id="search-status" role="status" aria-live="polite"', html)
        self.assertIn('id="graph-fallback" role="status" hidden', html)
        self.assertIn("The 3D view is unavailable. Search questions and topics below", re.sub(r"\s+", " ", html))
        self.assertIn("<noscript>", html)
        self.assertIn('integrity="sha384-', html)

    def test_particles_only_on_active_links_and_no_motion_when_reduced(self):
        html = render_html(self.GRAPH)
        self.assertIn(".linkDirectionalParticles(link => linkParticles(link))", html)
        self.assertNotIn("link.type === 'cross-link' ? 3 : 0", html)
        self.assertIn("if (reducedMotion.matches || link.type !== 'cross-link') return 0;", html)
        # Every animated camera move goes through the helper that honours the setting.
        self.assertIn("return reducedMotion.matches ? 0 : ms;", html)
        self.assertIn("cameraTime(2000)", html)
        self.assertIn("cameraTime(220)", html)

    def test_graph_follows_the_window_size(self):
        html = render_html(self.GRAPH)
        self.assertIn("window.addEventListener('resize'", html)
        self.assertIn("if (Graph) Graph.width(window.innerWidth).height(window.innerHeight);", html)

    def test_zoom_measures_from_the_point_the_camera_looks_at(self):
        html = render_html(self.GRAPH)
        zoom = html[html.index("function zoomByFactor") : html.index("getElementById('zoom-in')")]
        self.assertIn("const { x, y, z } = Graph.controls().target;", zoom)
        self.assertIn("Math.hypot(pos.x - x, pos.y - y, pos.z - z)", zoom)
        # The camera keeps looking at that point.
        self.assertIn("{ x, y, z },", zoom)


class LinkCheckTests(unittest.TestCase):
    PAGE = '# Title\n\n## 🗺️ All *Questions*\n\n## Same\n\n## Same\n\n<a id="custom"></a>\n\n```bash\n# not a heading\n```\n'

    def problems(self, text: str) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "page.md"
            page.write_text(text, encoding="utf-8")
            (Path(tmp) / "README.md").write_text(self.PAGE, encoding="utf-8")
            (Path(tmp) / "topic").mkdir()
            return [p for target in LINK_RE.findall(CODE_SPAN_RE.sub("", text)) if (p := link_problem(page, target))]

    def test_broken_links_are_reported(self):
        for link in (
            "[a](does-not-exist.md)",
            "![a](does-not-exist.png)",
            '[a](./nope.md "title")',
            "[a](./nope.md 'title')",
            "[a](<./nope.md>)",
            "[a](./nope.md)",
            "[a](./README.md#nope)",
            "[a](#nope)",
            "[![a](README.md)](nope.md)",
            "[a](./README.md#not-a-heading)",
        ):
            with self.subTest(link=link):
                self.assertEqual(len(self.problems(f"# Page\n\n{link}\n")), 1)

    def test_working_and_external_links_pass(self):
        for link in (
            "[a](README.md)",
            '[a](./README.md "title")',
            "[a](./README.md#title)",
            "[a](./README.md#️-all-questions)",
            "[a](README.md#same-1)",
            "[a](README.md#custom)",
            "[a](README.md?plain=1#L3)",
            "[a](#page)",
            "[a](topic)",
            "[a](https://example.com/nope.md#x)",
            "[a](mailto:someone@example.com)",
            "`[a](nope.md)`",
        ):
            with self.subTest(link=link):
                self.assertEqual(self.problems(f"# Page\n\n{link}\n"), [])

    def test_anchors_match_the_ones_github_makes(self):
        self.assertEqual(anchors("## CI/CD & `GitOps`: what's new?\n"), {"cicd--gitops-whats-new"})


class QuestionSectionTests(unittest.TestCase):
    FOOTER = "[⬅ Back to Docker](./README.md) · [All topics](../README.md)"
    PARTS = ("**Short answer:** Yes.", "## Detail", "## Example", "## Interview tips", FOOTER)

    def test_complete_page_passes(self):
        self.assertEqual(section_problems("docker", "\n\n".join(self.PARTS)), [])

    def test_each_missing_part_is_reported(self):
        for missing in self.PARTS:
            with self.subTest(missing=missing):
                body = "\n\n".join(part for part in self.PARTS if part != missing)
                self.assertEqual(len(section_problems("docker", body)), 1)

    def test_headings_inside_code_do_not_count(self):
        body = "\n\n".join(self.PARTS).replace("## Example", "```text\n## Example\n```")
        self.assertEqual(section_problems("docker", body), ["missing the `## Example` section"])

    def test_interview_experience_lists_questions_instead(self):
        body = f"## Questions\n\n1. What is DNS?\n\n{self.FOOTER}"
        self.assertEqual(section_problems("interview-experience", body), [])
        self.assertEqual(len(section_problems("docker", body)), 4)

    def test_missing_topic_tag_is_reported(self):
        topics = load_topics()
        question = topics[0].questions[0]
        self.addCleanup(setattr, question, "tags", question.tags)
        question.tags = ["devops", "interview-questions"]
        errors: list[str] = []
        check_questions(topics, errors)
        self.assertEqual(len(errors), 1)
        self.assertIn(f"missing required tag(s): {topics[0].directory}", errors[0])


def run_script(script: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPTS / script), *args],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


class CommittedOutputIsFreshTests(unittest.TestCase):
    """Each generator's --check mode must pass against the committed files."""

    def assert_check_passes(self, script: str, *args: str) -> None:
        result = run_script(script, *args)
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)

    def test_new_topic_form_matches_table_of_contents(self):
        form = REPO_ROOT / ".github" / "ISSUE_TEMPLATE" / "4-new-topic.yml"
        # Read the plain list in the group dropdown without adding a YAML dependency.
        field = form.read_text(encoding="utf-8").split("id: group", 1)[1].split("  - type:", 1)[0]
        options = field.split("options:", 1)[1].split("validations:", 1)[0]
        names = re.findall(r"^\s*- (.+)$", options, re.MULTILINE)
        groups = [name for name, _, _ in grouped_topics(load_topics())]
        self.assertEqual(names, [*groups, "Not sure"])

    def test_indexes(self):
        self.assert_check_passes("generate_indexes.py", "--check")

    def test_related_concepts(self):
        self.assert_check_passes("inject_wikilinks.py", "--check")

    def test_knowledge_graph(self):
        self.assert_check_passes("build_knowledge_graph.py", "--check")

    def test_quiz_feed(self):
        self.assert_check_passes("build_quiz_data.py", "--check", "--quiet")

    def test_content_validation(self):
        self.assert_check_passes("validate_content.py", "--quiet")


class CheckModeDetectsStaleOutputTests(unittest.TestCase):
    """--check must fail on stale or missing output, and must not write anything."""

    def assert_check_fails(self, script: str, *args: str) -> None:
        result = run_script(script, "--check", *args)
        self.assertEqual(result.returncode, 1, msg=result.stdout + result.stderr)

    def test_knowledge_graph_stale_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            stale = Path(tmp) / "index.html"
            stale.write_text("<!DOCTYPE html><p>stale</p>", encoding="utf-8")
            self.assert_check_fails("build_knowledge_graph.py", "--output", str(stale))
            self.assertEqual(stale.read_text(encoding="utf-8"), "<!DOCTYPE html><p>stale</p>")

    def test_knowledge_graph_missing_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "index.html"
            self.assert_check_fails("build_knowledge_graph.py", "--output", str(missing))
            self.assertFalse(missing.exists())

    def test_quiz_feed_missing_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assert_check_fails("build_quiz_data.py", "--quiet", "--output-dir", tmp)
            self.assertEqual(list(Path(tmp).iterdir()), [])

    def test_every_generator_names_the_one_command(self):
        """One edit can make several of them stale, so each names the command that fixes them all."""
        with tempfile.TemporaryDirectory() as tmp:
            for script, args in (
                ("build_knowledge_graph.py", ["--output", str(Path(tmp) / "index.html")]),
                ("build_quiz_data.py", ["--quiet", "--output-dir", tmp]),
            ):
                with self.subTest(script=script):
                    self.assertIn("python3 scripts/regenerate_all.py", run_script(script, "--check", *args).stderr)


class RegenerateAllTests(unittest.TestCase):
    """Order and exit codes, with small stand-ins for the four generators."""

    def run_all(self, *args: str, fails: str) -> tuple[int, list[str], str]:
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "log"
            for name in regenerate_all.GENERATORS:
                stub = f"import sys\nopen({str(log)!r}, 'a').write(' '.join([{name!r}, *sys.argv[1:]]) + '\\n')\n"
                (Path(tmp) / name).write_text(f"{stub}sys.exit({int(name == fails)})\n", encoding="utf-8")
            err = io.StringIO()
            with (
                mock.patch.object(regenerate_all, "SCRIPTS_DIR", Path(tmp)),
                mock.patch.object(sys, "argv", ["regenerate_all.py", *args]),
                contextlib.redirect_stdout(io.StringIO()),
                contextlib.redirect_stderr(err),
            ):
                code = regenerate_all.main()
            return code, log.read_text(encoding="utf-8").splitlines(), err.getvalue()

    def test_check_reports_every_generator_and_names_the_command(self):
        code, ran, err = self.run_all("--check", fails=regenerate_all.GENERATORS[0])
        self.assertEqual(code, 1)
        self.assertEqual(ran, [f"{name} --check" for name in regenerate_all.GENERATORS])
        self.assertIn("run: python3 scripts/regenerate_all.py", err)

    def test_related_links_are_written_before_what_is_built_from_them(self):
        code, ran, _ = self.run_all(fails="")
        self.assertEqual(code, 0)
        self.assertEqual(ran, list(regenerate_all.GENERATORS))
        self.assertLess(ran.index("inject_wikilinks.py"), ran.index("build_knowledge_graph.py"))
        self.assertLess(ran.index("inject_wikilinks.py"), ran.index("build_quiz_data.py"))

    def test_writing_stops_at_a_generator_that_fails(self):
        code, ran, err = self.run_all(fails="inject_wikilinks.py")
        self.assertEqual(code, 1)
        self.assertEqual(ran, ["generate_indexes.py", "inject_wikilinks.py"])
        self.assertIn("inject_wikilinks.py failed", err)


if __name__ == "__main__":
    unittest.main()
