# Kaggle MCP Tool Definitions

Reference of the **56 tools documented** on `https://www.kaggle.com/docs/mcp` across 6 categories, plus **20 additional tools** exposed on the live `https://www.kaggle.com/mcp` server (`tools/list`, 76 tools total).

> **Invocation shape:** Except for `authorize` (empty `{}`), Kaggle MCP tools expect parameters wrapped inside a `"request"` object: `{"request": { ... }}`. Use `python scripts/kaggle_mcp_call.py --schema <tool_name>` to inspect the exact live JSON schema (including nullable/has-presence fields).

---

## 1. Notebooks (10 tools)

| Tool | Description | Key Request Fields (`request.*`) |
| :--- | :--- | :--- |
| `cancel_notebook_session` | Cancel a running notebook session | `kernel_session_id` (`int32`) |
| `create_notebook_session` | Start a new notebook session (long-running op) | `slug` (`{username}/{kernel-slug}`), `language` (`python`/`r`/`rmarkdown`), `kernel_type` (`notebook`/`script`), `docker_image`, `machine_shape`, `enable_internet` (`bool`) |
| `download_notebook_output` | Get redirect URL to download an output file | `owner_slug`, `kernel_slug`, `file_path`, `version_number` (`int32`) |
| `download_notebook_output_zip` | Download zipped output of a notebook session | `kernel_session_id` (`int32`) |
| `get_notebook_info` | Fetch notebook metadata and source blob | `user_name`, `kernel_slug` |
| `get_notebook_session_status` | Poll session state (`QUEUED`, `RUNNING`, `COMPLETE`, `ERROR`, etc.) | `user_name`, `kernel_slug` |
| `list_notebook_files` | List files in a notebook | `user_name`, `kernel_slug`, `page_size`, `page_token` |
| `list_notebook_session_output` | List output files and logs of a session | `user_name`, `kernel_slug`, `page_size`, `page_token` |
| `save_notebook` | Save and run a notebook from top to bottom | `id`, `slug`, `new_title`, `text`, `language`, `kernel_type`, `is_private`, `enable_internet`, `machine_shape`, `dataset_data_sources`, `kernel_data_sources`, `competition_data_sources`, `model_data_sources`, `category_ids`, `docker_image_pinning_type` *(Note: `enable_gpu` and `enable_tpu` are **deprecated** in favor of `machine_shape`)* |
| `search_notebooks` | Search notebooks | `user`, `search`, `competition`, `dataset`, `parent_kernel`, `group` (`PROFILE`, `UPVOTED`, `EVERYONE`, etc.), `kernel_type`, `language`, `output_type`, `sort_by`, `page`, `page_size`, `page_token` |

---

## 2. Benchmarks (2 documented tools)

| Tool | Description | Key Request Fields (`request.*`) |
| :--- | :--- | :--- |
| `create_benchmark_task_from_prompt` | Create a new benchmark task from a prompt | `prompt` (`string`) |
| `get_benchmark_leaderboard` | Get leaderboard rows for a benchmark | `owner_slug`, `benchmark_slug`, `version_number` (`int32`) |

---

## 3. Competitions (14 tools)

| Tool | Description | Key Request Fields (`request.*`) |
| :--- | :--- | :--- |
| `create_code_competition_submission` | Submit a notebook kernel to a competition | `competition_name`, `kernel_owner`, `kernel_slug`, `kernel_version` (`int32`), `file_name`, `submission_description` |
| `submit_to_competition` | Submit a file using `blob_file_tokens` | `competition_name`, `blob_file_tokens`, `submission_description` |
| `download_competition_data_file` | Get download URL for a single competition file | `competition_name`, `file_name` |
| `download_competition_data_files` | Get download URL for all competition data files | `competition_name` |
| `download_competition_leaderboard` | Download competition leaderboard | `competition_name` |
| `get_competition` | Fetch competition metadata and rules summary | `competition_name` |
| `get_competition_data_files_summary` | Summary of competition data files | `competition_name` |
| `get_competition_leaderboard` | Paginated competition leaderboard | `competition_name`, `override_public` (`bool`), `page_size`, `page_token` |
| `get_competition_submission` | Get submission metadata and scores | `ref` (`int32`) |
| `search_competitions` | Search competitions | `search`, `group`, `category`, `sort_by`, `page`, `page_token`, `page_size` |
| `list_competition_data_files` | List data files in a competition | `competition_name`, `page_size`, `page_token` |
| `list_competition_data_tree_files` | List data files by directory path | `competition_name`, `path`, `page_size`, `page_token` |
| `search_competition_submissions` | List submissions for a competition | `competition_name`, `sort_by`, `group`, `page`, `page_token`, `page_size` |
| `start_competition_submission_upload` | Get upload URL for a submission file | `competition_name`, `content_length` (`int64`), `last_modified_epoch_seconds` (`int64`), `file_name` |

---

## 4. Datasets (13 tools)

| Tool | Description | Key Request Fields (`request.*`) |
| :--- | :--- | :--- |
| `create_dataset` | Create a new dataset | `owner_slug`, `slug`, `title`, `license_name`, `is_private`, `files`, `subtitle`, `description`, `category_ids`, `directories` |
| `create_dataset_version` | Create a new dataset version by slug | `owner_slug`, `dataset_slug`, `body` |
| `create_dataset_version_by_id` | Create a new dataset version by id | `id` (`int32`), `body` |
| `download_dataset` | Get URL to download dataset or file | `owner_slug`, `dataset_slug`, `file_name`, `dataset_version_number`, `raw`, `hash_link` |
| `get_dataset_info` | Get dataset metadata and files | `owner_slug`, `dataset_slug` |
| `get_dataset_files_summary` | File and column summary | `owner_slug`, `dataset_slug`, `dataset_version_number` |
| `get_dataset_metadata` | Get dataset settings metadata | `owner_slug`, `dataset_slug` |
| `get_dataset_status` | Poll processing status (`DRAFT`, `PROCESSING`, `READY`, `ERROR`, etc.) | `owner_slug`, `dataset_slug` |
| `list_dataset_files` | List files in a dataset | `owner_slug`, `dataset_slug`, `dataset_version_number`, `page_token`, `page_size` |
| `search_datasets` | Search datasets | `search`, `user`, `group`, `sort_by`, `size`, `file_type`, `license`, `viewed`, `tag_ids`, `min_size`, `max_size`, `page`, `page_token`, `page_size` |
| `list_dataset_tree_files` | List dataset files by directory | `owner_slug`, `dataset_slug`, `dataset_version_number`, `path`, `page_token`, `page_size` |
| `update_dataset_metadata` | Update dataset metadata | `owner_slug`, `dataset_slug`, `settings` |
| `upload_dataset_file` | Start/upload a file to a dataset | `file_name`, `content_length`, `last_modified_epoch_seconds` |

---

## 5. Models (12 tools)

| Tool | Description | Key Request Fields (`request.*`) |
| :--- | :--- | :--- |
| `create_model` | Create a new model | `owner_slug`, `slug`, `title`, `subtitle`, `is_private`, `description`, `publish_time`, `provenance_sources` |
| `create_model_variation` | Create a model variation | `owner_slug`, `model_slug`, `body` |
| `create_model_variation_version` | Create a variation version | `owner_slug`, `model_slug`, `framework`, `instance_slug`, `body` |
| `download_model_variation_version` | Get download URL for variation version | `owner_slug`, `model_slug`, `framework`, `instance_slug`, `version_number`, `path` |
| `get_model` | Get model metadata | `owner_slug`, `model_slug` |
| `get_model_variation` | Get variation metadata | `owner_slug`, `model_slug`, `framework`, `instance_slug` |
| `list_models` | Search/list models | `search`, `sort_by`, `owner`, `page_size`, `page_token`, `only_vertex_models` |
| `list_model_variations` | List variations of a model | `owner_slug`, `model_slug`, `page_size`, `page_token` |
| `list_model_variation_versions` | List versions of a variation | `owner_slug`, `model_slug`, `instance_slug`, `framework`, `page_size`, `page_token` |
| `list_model_variation_version_files` | List files in a variation version | `owner_slug`, `model_slug`, `instance_slug`, `framework`, `version_number`, `page_size`, `page_token` |
| `update_model` | Update model metadata | `owner_slug`, `model_slug`, `title`, `subtitle`, `is_private`, `description`, `publish_time`, `provenance_sources`, `update_mask` |
| `update_model_variation` | Update variation metadata | `owner_slug`, `model_slug`, `framework`, `instance_slug`, `overview`, `usage`, `fine_tunable`, `training_data`, `update_mask`, `license_name`, `model_instance_type`, `base_model_instance`, `external_base_model_url` |

---

## 6. Hackathons (5 tools)

| Tool | Description | Key Request Fields (`request.*`) |
| :--- | :--- | :--- |
| `download_hackathon_write_ups` | Export hackathon write-ups as CSV text | `competition_id`, `competition_name` |
| `list_hackathon_write_ups` | List hackathon submission write-ups | `competition_name`, `hackathon_track_ids`, `page_size`, `page_token` |
| `get_hackathon_write_up` | Get a single hackathon write-up | `competition_name`, `hackathon_write_up_id` |
| `get_hackathon_overview` | Get hackathon overview pages | `competition_name` |
| `list_hackathon_tracks` | List hackathon tracks | `competition_id` |

---

## 7. Additional Live Server Tools (discovered via `tools/list`)

In addition to the 56 tools listed in the docs UI, the live `https://www.kaggle.com/mcp` endpoint also exposes:

- **Account & Auth:** `authorize`, `get_user_profile`, `get_accelerator_quota`
- **Search & Content:** `search_content`
- **Benchmark Arenas:** `create_benchmark_arena_settings`, `get_benchmark_arena_settings`, `update_benchmark_arena_settings`, `list_benchmark_arena_combinations`, `update_benchmark_arena_combinations`
- **Forums & Discussions:** `list_forums`, `get_forum`, `list_forum_topics`, `get_forum_topic`, `list_topic_messages`, `list_competition_topics`, `list_competition_pages`
- **Write-ups & Episodes:** `get_writeup`, `get_writeup_by_slug`, `get_writeup_by_topic`, `get_resolved_writeup_links`, `list_team_public_submissions`, `list_submission_episodes`, `get_episode_replay`, `get_episode_agent_logs`
