# Standard Test Cases (Shared Dataset Verification)

**Tester:** Heart B. Albayalde
**Role:** Testing and Documentation Lead    
**Branch:** `testing-and-documentation-lead`

Note: All groups must test their search engine against `dataset/docs/` (**30 documents**, ~2,855 total words, ~1,164 unique words). Because every group uses the same files, your top results and autocorrect suggestions should closely match the expected outputs below.

---

## 1. Search & Ranking Test Queries

| Test ID | Test Query | Expected Top #1 Document| Other Expected Top Matches | Actual Output | Status | Notes |
| :---- | :--- | :--- | :--- |:--- | :--- | :--- |
| `RT01` | `dijkstra`        | `doc10_dijkstra_shortest_path.txt`        | `doc24_routing_protocols.txt`, `doc06_heaps_priority_queues.txt`           |
| `RT02` | `binary search`   | `doc08_binary_search_algorithm.txt`       | `doc04_binary_search_trees.txt`, `doc09_graph_traversal_bfs_dfs.txt`       |
| `RT03` | `cache memory`    | `doc15_cache_memory_hierarchy.txt`        | `doc20_virtual_memory_paging.txt`, `doc14_cpu_architecture_pipelining.txt` |
| `RT04` | `inverted index`  | `doc28_search_engines_inverted_index.txt` | `doc03_hash_tables.txt`, `doc27_relational_databases_sql.txt`              |
| `RT05` | `microcontroller` | `doc13_microcontrollers_and_arduino.txt`  | `doc17_fpga_and_verilog.txt`                                               |

---

## 2. Autocomplete (Prefix) Test Cases

| Test ID | Typed Prefix | Expected Suggestions| Actual Output | Status | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `AP01` | `alg`        | `algorithms`, `algorithm`, `algebra`           |
| `AP02` | `bin`        | `binary`                                       |
| `AP03` | `net`        | `network`, `networks`, `networking`            |
| `AP04` | `mem`        | `memory`, `memoization`                        |

---

## 3. Autocorrect (Typo) Test Cases

| Test ID | Misspelled Input | Expected Correction | Edit Distance | Actual Output | Status | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `AT01` | `algoritm`       | `algorithm`         |       1       |
| `AT02` | `dijksta`        | `dijkstra`          |       1       |
| `AT03` | `binaary`        | `binary`            |       1       |
| `AT04` | `microcontroler` | `microcontroller`   |       1       |
| `AT05` | `databse`        | `database`          |       1       |
| `AT06` | `compilor`       | `compiler`          |       1       |
| `AT07` | `netwrok`        | `network`           |       2       |

## GUI & Integration (Combined Flow)
| Test ID | Test Steps | Expected Output | Actual Output | Status | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `GUI01` | Type typo → click suggestion → click Search | Dropdown appears, corrected query runs, ranked results display |
| `GUI-02` | Click Clear / Reset button | Search bar and results clear properly | 

---

## Bug Report Summary
| Bug ID | Module | Description | Steps to Reproduce | Status |
| :--- | :--- | :--- | :--- | :--- |
| `BUG01` | 
