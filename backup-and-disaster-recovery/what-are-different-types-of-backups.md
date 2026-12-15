---
title: "What are different types of backups?"
id: 62
category: "Backup and Disaster Recovery"
difficulty: "Beginner"
tags:
  - devops
  - backup-and-disaster-recovery
  - interview-questions
---

# What are different types of backups?

**Short answer:** Full (everything, every time), incremental (changes since the last backup of any type), differential (changes since the last full backup), plus snapshots, continuous data protection, and synthetic fulls.

## Detail

| Type             | What it copies                         | Backup time            | Storage    | Restore complexity              |
| ---------------- | -------------------------------------- | ---------------------- | ---------- | ------------------------------- |
| Full             | All data                               | Longest                | Largest    | Simplest - one set              |
| Incremental      | Changes since last backup of any type  | Shortest               | Smallest   | Full + every increment in order |
| Differential     | Changes since last full                | Medium                 | Medium     | Full + one differential         |
| Synthetic full   | Server-side merge of full + increments | Short (no client load) | Full-sized | Simple                          |
| Snapshot         | Point-in-time block/volume state       | Near instant           | Delta only | Very fast, same storage system  |
| Continuous (CDP) | Every write, journalled                | Continuous             | High       | Restore to any second           |

**A typical schedule:** a weekly full, daily incrementals, monthly fulls retained for a year. This balances backup window, storage cost, and restore complexity.

**Important qualifiers**

- **Application-consistent vs crash-consistent.** A snapshot taken while a database is mid-write is crash-consistent - it may need recovery on restore. Application-consistent backups quiesce the application or use its native tooling (`pg_dump`, `mysqldump`, log shipping).
- **Snapshots are not backups** when they live on the same storage system as the data. Losing the volume loses both. Copy them to an independent location.
- **Point-in-time recovery** from continuous log archiving (WAL, binlog) is what lets you restore to the moment before a bad migration.
- **Restore chain risk**: one corrupt incremental invalidates everything after it - which is why increments are verified, not assumed.

## Example

GNU `tar` shows the full / incremental / differential mechanics directly: the snapshot file records what has already been backed up.

```bash
# Sunday: level-0 full backup; data.snar records file state
tar --create --gzip --file=full.tgz --listed-incremental=data.snar /srv/data

# Incremental: each run diffs against the updated snapshot (changes since the LAST backup)
tar --create --gzip --file=inc-mon.tgz --listed-incremental=data.snar /srv/data

# Differential: diff against a copy of the level-0 snapshot every time (changes since the FULL)
cp level0.snar diff.snar   # level0.snar = copy of data.snar taken right after the full
tar --create --gzip --file=diff-tue.tgz --listed-incremental=diff.snar /srv/data

# Restore: full first, then increments in order (incremental) or just the latest differential
tar --extract --gzip --file=full.tgz --listed-incremental=/dev/null -C /restore
tar --extract --gzip --file=inc-mon.tgz --listed-incremental=/dev/null -C /restore
```

## Interview tips

- The incremental-versus-differential trade-off (backup speed vs restore speed) is the classic exam question.
- Application-consistent backups for databases is the detail that shows production experience.
- Always close with verification: checksums, test restores, and monitoring of backup job outcomes.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What is Database Backup Strategy?]] (`#114`): [What is Database Backup Strategy?](../database-management-in-devops/what-is-database-backup-strategy.md)
- [[How do you back up and restore a Kubernetes cluster?]] (`#451`): [How do you back up and restore a Kubernetes cluster?](../container-orchestration-advanced/how-do-you-back-up-and-restore-a-kubernetes-cluster.md)
- [[What is Disaster Recovery?]] (`#60`): [What is Disaster Recovery?](../scalability-and-high-availability/what-is-disaster-recovery.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Backup and Disaster Recovery](./README.md) · [All topics](../README.md)
