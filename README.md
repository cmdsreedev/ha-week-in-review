# Week in Review for Home Assistant

A custom Home Assistant integration that summarizes notable changes in your home over the last seven days using Home Assistant's recorder history. It creates local sensors for the number of entities that changed, state changes observed, and the most active entities, with a configurable minimum-change threshold. No cloud account or external service is required.

> Early development: this is an initial release candidate. History availability depends on your recorder configuration and retention period.

## Features

- Config-flow setup from **Settings → Devices & services → Add integration**.
- Weekly summary sensors refreshed on a schedule and at startup.
- Uses the Home Assistant recorder; does not send history off your system.
- Configurable scan interval and minimum activity threshold.
- Excludes common high-churn entities (for example, timestamps and signal strength) by default, with options to select domains.

## Install (HACS custom repository)

1. In HACS, open **Integrations → ⋮ → Custom repositories**.
2. Add this repository's GitHub URL and choose **Integration**.
3. Install **Week in Review** and restart Home Assistant.
4. Go to **Settings → Devices & services → Add integration**, search for **Week in Review**, and finish setup.

Manual install: copy `custom_components/week_in_review` into your Home Assistant `config/custom_components/` directory, restart, then add the integration from the UI.

## Entities

The integration exposes summary sensors for the previous seven days, including:

- **Entities changed** — distinct entities with at least the configured number of recorded state changes.
- **State changes** — total state transitions found in the selected history window.
- **Most active entities** — entity IDs ranked by recorded state changes (attributes).

The time window is rolling, not a calendar week. Recorder purging or excluded entities can reduce the available history.

## Development

```sh
python3 -m unittest discover -s tests -v
python3 -m compileall -q custom_components
```

For Home Assistant's integration validation, run Hassfest from a Home Assistant Core checkout:

```sh
python -m script.hassfest --integration-path /path/to/this/repo/custom_components/week_in_review
```

## Privacy

All processing happens in Home Assistant against its local recorder database. The integration makes no outbound network requests. Recorder exclusions still apply; it cannot summarize data that was not retained.

## License

MIT. See [LICENSE](LICENSE).
