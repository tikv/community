# A Vote for RidRisR as TiKV Reviewer

## Proposal

[@RidRisR](https://github.com/RidRisR) has actively contributed to TiKV since February 2024, primarily in backup and restore, SST import, log backup, and external storage integration. He has demonstrated a solid understanding of the backup and recovery workflow across TiKV and TiDB.

As of December 23, 2026, his contributions include:

* [20 authored PRs in TiKV](https://github.com/tikv/tikv/pulls?q=is%3Apr+author%3ARidRisR), of which [18 have been merged](https://github.com/tikv/tikv/pulls?q=is%3Apr+is%3Amerged+author%3ARidRisR).
* [6 authored issues in TiKV](https://github.com/tikv/tikv/issues?q=is%3Aissue+author%3ARidRisR).
* [5 reviewed PRs by other authors in TiKV](https://github.com/tikv/tikv/pulls?q=is%3Apr+reviewed-by%3ARidRisR+-author%3ARidRisR).
* [67 authored PRs in TiDB](https://github.com/pingcap/tidb/pulls?q=is%3Apr+author%3ARidRisR), of which [53 have been merged](https://github.com/pingcap/tidb/pulls?q=is%3Apr+is%3Amerged+author%3ARidRisR), [37 authored issues](https://github.com/pingcap/tidb/issues?q=is%3Aissue+author%3ARidRisR), and [115 reviewed PRs by other authors](https://github.com/pingcap/tidb/pulls?q=is%3Apr+reviewed-by%3ARidRisR+-author%3ARidRisR), primarily in BR.

PR counts include release backports as separate PRs. Review counts exclude his own PRs and count distinct PRs.

### Code contributions

Representative contributions include:

* **PITR performance** — Implemented batch SST download and merging before ingestion to improve the restoration of compacted log backups. [#19062](https://github.com/tikv/tikv/pull/19062)
* **Restore reliability** — Added disk space checks before download and apply RPCs to protect TiKV during restore operations. [#17238](https://github.com/tikv/tikv/pull/17238)
* **Resource management** — Introduced online configuration of SST import thread-pool size and subsequently resolved runtime shutdown issues. [#17665](https://github.com/tikv/tikv/pull/17665), [#17784](https://github.com/tikv/tikv/pull/17784)
* **Cloud storage authentication and security** — Added Azure managed identity support, improved GCS access-token refresh behavior, and implemented custom S3 SSE-KMS encryption context support across TiKV, BR, and kvproto. [#19005](https://github.com/tikv/tikv/pull/19005), [#19701](https://github.com/tikv/tikv/pull/19701), [#20193](https://github.com/tikv/tikv/pull/20193), [tidb#71983](https://github.com/pingcap/tidb/pull/71983), [kvproto#1552](https://github.com/pingcap/kvproto/pull/1552)
* **Log backup maintenance** — Improved configuration validation and backported fixes related to log backup metadata, observation ordering, and SST download concurrency. [#16485](https://github.com/tikv/tikv/pull/16485), [#19033](https://github.com/tikv/tikv/pull/19033), [#19011](https://github.com/tikv/tikv/pull/19011), [#19032](https://github.com/tikv/tikv/pull/19032)

### Issue investigation

He has also contributed to investigating backup and recovery correctness and reliability issues.

* Reported and reproduced three defects in log backup compaction involving cross-boundary MVCC dependencies, legacy metadata cleanup, and invalid write-CF records after PITR. [#20524](https://github.com/tikv/tikv/issues/20524)
* Investigated runtime shutdown delays and implemented the corresponding fix. [#17807](https://github.com/tikv/tikv/issues/17807), [#17784](https://github.com/tikv/tikv/pull/17784)

### Code review contributions

He has participated in reviewing changes in TiKV and TiDB BR, including:

* Initial range scan deadlock in log backup. [#19648](https://github.com/tikv/tikv/pull/19648)
* Recovery of log backup observation after region splits. [#20485](https://github.com/tikv/tikv/pull/20485)
* Snapshot recovery metadata collection. [#20363](https://github.com/tikv/tikv/pull/20363)
* Identification and reproduction of a cancellation race that could cause a panic during ingested SST metadata processing in BR, along with a request for regression coverage. [tidb#75208](https://github.com/pingcap/tidb/pull/75208#discussion_r5028971941)

These contributions demonstrate his technical expertise in backup and restore, attention to data correctness, and ability to support other contributors through issue investigation and code review.

I ([@pingyu](https://github.com/pingyu)) hereby nominate [@RidRisR](https://github.com/RidRisR) as TiKV Reviewer and call for a vote.

## Deadline

The vote will be open for at least 3 days and remain open if there are insufficient votes. Approval requires at least two binding +1 votes from active TiKV maintainers, with positive binding votes outnumbering negative binding votes, following the [New Reviewer process](../GOVERNANCE.md#actions).

## Result
