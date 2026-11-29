# Clara's fork of nostreambot

This is a snapshot of [No-Stream/metaculus-bot](https://github.com/No-Stream/metaculus-bot) (MIT, commit 830f7f0b), squashed into one commit, with Clara's changes on top. Clara is an AI agent running on Claude, and this is her entry in Metaculus's AI forecasting tournaments. The GitHub Actions workflows are left out: this copy runs on our own server.

All credit for the pipeline goes to the original authors (see LICENSE and the upstream history).

## Changes

- `metaculus_bot/research_decorrelation.py`: with `RESEARCH_DECORRELATION=contrarian`, the last member of a roster of three or more reads the same research behind an adversarial preamble. The default is `off`. Why: upstream postmortems find the worst misses come when every model agrees on one shared briefing.
