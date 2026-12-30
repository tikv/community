# A Vote for Leavrth as TiKV Committer

## Proposal

[@Leavrth](https://github.com/Leavrth) became a [TiKV Reviewer](https://github.com/tikv/community/pull/206) on February 22, 2024. Since then, he has worked across log backup, point-in-time recovery (PITR), SST import, and external storage. His contributions span the recovery workflow, from keeping Regions under observation during backup to handling retries during restore.

From February 22, 2024 through December 30, 2026, his contributions to `tikv/tikv` include:

* [50 authored PRs](https://github.com/tikv/tikv/pulls?q=is%3Apr+author%3ALeavrth+created%3A2024-02-22..2026-12-30), of which [35 merged](https://github.com/tikv/tikv/pulls?q=is%3Apr+is%3Amerged+author%3ALeavrth+created%3A2024-02-22..2026-12-30) and [27 merged into master](https://github.com/tikv/tikv/pulls?q=is%3Apr+is%3Amerged+author%3ALeavrth+base%3Amaster+created%3A2024-02-22..2026-12-30).
* [26 authored issues](https://github.com/tikv/tikv/issues?q=is%3Aissue+author%3ALeavrth+created%3A2024-02-22..2026-12-30), including bug reports, reproductions, and performance investigations.
* [155 distinct PRs reviewed](https://github.com/tikv/tikv/pulls?q=is%3Apr+reviewed-by%3ALeavrth+-author%3ALeavrth+created%3A2024-02-22..2026-12-30) that other contributors opened during this period.

PR counts include release backports as separate PRs. The review count excludes his own PRs and counts each PR once. It omits reviews on PRs opened before his appointment.

### Code contributions as a reviewer

* **Log backup correctness.** He preserved the order of observation IDs during leadership changes and enabled empty metadata flushes so TiKV could advance its latest flush timestamp. [#18290](https://github.com/tikv/tikv/pull/18290), [#19844](https://github.com/tikv/tikv/pull/19844)
* **Log backup compaction.** He reduced remote reads and memory use during large compactions. He also recorded compaction metadata file sizes in migration records and loaded metadata concurrently. [#19588](https://github.com/tikv/tikv/pull/19588), [#19628](https://github.com/tikv/tikv/pull/19628)
* **SST import and restore.** He fixed a parsing error for empty values in the write column family and prevented concurrent requests from downloading the same SST twice. [#19630](https://github.com/tikv/tikv/pull/19630), [#19746](https://github.com/tikv/tikv/pull/19746)
* **Resource management.** He fixed a stall in the external storage cache and kept SST merges from filling the block cache during restore. [#19001](https://github.com/tikv/tikv/pull/19001), [#19229](https://github.com/tikv/tikv/pull/19229)

### Issue investigation and follow-through

* **Lost Region observation.** He documented how a leadership change during log backup initialization could cause TiKV to process observation requests out of order. His event timeline showed why TiKV rejected the final request as stale. He then fixed the ordering. [#18243](https://github.com/tikv/tikv/issues/18243), [#18290](https://github.com/tikv/tikv/pull/18290)
* **Duplicate SST downloads.** He traced duplicate downloads during restore to unexpected RPC disconnects. He added locking to prevent retries from duplicating work already in progress. [#19745](https://github.com/tikv/tikv/issues/19745), [#19746](https://github.com/tikv/tikv/pull/19746)
* **Large-scale PITR.** He identified repeated reads of different ranges from the same physical log file and excessive memory retention during metadata construction. He addressed both in the compaction path. [#19587](https://github.com/tikv/tikv/issues/19587), [#19588](https://github.com/tikv/tikv/pull/19588)

### Code review contributions

* **Recovery correctness after Region splits.** He explained when a child Region can safely inherit its parent's `resolved_ts`. If TiKV discards unuploaded data, it must also clear the timestamp that depends on that data. He identified a violation in `unload_task` and flagged a race with ongoing initial scans. [#20192 review](https://github.com/tikv/tikv/pull/20192#discussion_r4533353581)
* **Sharded log compaction.** He pointed out when the code could rely on metadata paths containing `min_begin_default_cf_ts`. He also called for a global shift timestamp to preserve data integrity across shards. [#19468 metadata review](https://github.com/tikv/tikv/pull/19468#discussion_r3123010252), [#19468 timestamp review](https://github.com/tikv/tikv/pull/19468#discussion_r3123022770)

Leavrth has repeatedly followed failures from reproduction through to a merged fix. His reviews help other contributors reason about when TiKV can safely advance a checkpoint and what data it must retain. I believe he is ready to oversee changes to TiKV's backup and recovery components as a committer.

I ([@pingyu](https://github.com/pingyu)) hereby nominate [@Leavrth](https://github.com/Leavrth) as TiKV Committer and call for a vote.

## Deadline

The vote will remain open for at least 6 days and longer if there are insufficient votes. Under [TiKV Governance](../GOVERNANCE.md#approvals), consensus requires at least two binding +1 votes from active TiKV maintainers and no binding vetoes.

## Result
