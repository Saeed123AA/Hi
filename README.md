# Pancreatic Cancer Research

Plain-language summaries of published pancreatic cancer research, with a source for every number, open for anyone to check and correct.

**This is not medical advice.** If you have symptoms or a family history, talk to a doctor.

## Status

Early stage. One topic is written. No clinician or scientist has reviewed it yet. This project has not found a treatment or made a new discovery.

## Topics

| Topic | Status |
|---|---|
| [Early detection](topics/early-detection.md) | First draft, needs expert review |
| Drug resistance | Planned |
| New treatments in trials | Planned |

## Tool

`tools/screening_calculator.py` shows what happens when a test is used on a large group: cancers found, cancers missed and false alarms. It needs only Python 3.

    python3 tools/screening_calculator.py --rate 0.0071 --sensitivity 0.908 --specificity 0.97

## Who works on this

- **[@Saeed123AA](https://github.com/Saeed123AA)**: founder and project lead. Not a doctor or scientist.
- **Claude (AI model by Anthropic)**: research assistant. Helps search the literature and draft the summaries. Not an author or owner of this project.

See [METHODS.md](METHODS.md) for how the work is done.

## Help wanted

Doctors, researchers and patients: if something is wrong or missing, open an issue with a link to the source. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).
