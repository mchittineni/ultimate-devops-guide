---
title: "What is Configuration Management?"
id: 51
category: "Configuration Management"
difficulty: "Beginner"
tags:
  - devops
  - configuration-management
  - interview-questions
---

# What is Configuration Management?

**Short answer:** Configuration management is the practice of defining, applying, and continuously enforcing the desired state of systems - packages, files, services, users - from version-controlled definitions, so every machine is consistent and drift is corrected automatically.

## Detail

Without it, servers become snowflakes: each hand-tuned differently, none reproducible, and nobody sure why production behaves differently from staging. Configuration management makes the desired state explicit and executable.

**Core concepts**

- **Desired state** - declared in code (playbooks, manifests, recipes), stored in Git.
- **Idempotency** - applying the definition repeatedly produces the same result; only actual differences cause change.
- **Convergence** - each run moves the system towards the desired state and reports what it changed.
- **Drift detection** - a dry run (`--check`, `--noop`) shows where reality has diverged, whether from manual change or failed automation.
- **Inventory and classification** - which nodes get which roles.

**Push vs pull.** Push tools (Ansible) connect out to nodes on demand - simple, no agent, good for orchestrated sequences. Pull tools (Puppet, Chef, Salt with minions) run an agent that periodically fetches and applies its catalogue - better for continuous enforcement at large scale.

**Where it is heading.** Immutable infrastructure has absorbed much of this work: instead of converging a long-lived server, you bake an image (Packer) or build a container and replace the instance entirely. Configuration management remains essential for the estates that cannot be made immutable, and for golden-image builds themselves.

**The limits.** Configuration management only controls what it declares - anything not in the code can still drift - and continuous convergence against live hosts means every run is a change to production, so a bad commit spreads fleet-wide at the next run unless you roll out in batches. Push tools only correct drift when someone runs them; pull agents need their own infrastructure (servers, certificates, upgrades).

## Example

```yaml
# Desired state, not steps: safe to run repeatedly
- hosts: web
  become: true
  tasks:
    - name: Ensure chrony is installed
      ansible.builtin.package: { name: chrony, state: present }
    - name: Ensure the NTP config matches the template
      ansible.builtin.template: { src: chrony.conf.j2, dest: /etc/chrony.conf, mode: "0644" }
      notify: Restart chronyd
    - name: Ensure chronyd is running and enabled
      ansible.builtin.service: { name: chronyd, state: started, enabled: true }
  handlers:
    - name: Restart chronyd
      ansible.builtin.service: { name: chronyd, state: restarted }
```

```bash
ansible-playbook ntp.yml --check --diff   # drift report: what would change, and how
ansible-playbook ntp.yml                  # converge; a second run should report changed=0
```

## Interview tips

- Idempotency is the concept to define precisely - it is what separates configuration management from scripting.
- Explain drift and how you detect it before you are asked.
- Show awareness that containers and immutable infrastructure change the role of these tools rather than eliminating it.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What is immutable infrastructure and how do you adopt it?]] (`#421`): [What is immutable infrastructure and how do you adopt it?](../infrastructure-as-code/what-is-immutable-infrastructure-and-how-do-you-adopt-it.md)
- [[What is Infrastructure as Code?]] (`#26`): [What is Infrastructure as Code?](../infrastructure-as-code/what-is-infrastructure-as-code.md)
- [[What is GitOps and how does it fundamentally change release management?]] (`#508`): [What is GitOps and how does it fundamentally change release management?](../core-devops-concepts/what-is-gitops-and-how-does-it-fundamentally-change-release-management.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Configuration Management](./README.md) · [All topics](../README.md)
