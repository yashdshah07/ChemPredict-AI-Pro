"""CLI for ordered, rerunnable research stages."""

import argparse

from .eda import analyze
from .evaluation import evaluate, tune
from .features import build
from .preprocess import acquire, prepare


def features():
    build()
    build(1)


def explain():
    from .explain import explain as run

    run()


def report():
    from .report import generate

    generate()


stages = {
    "collect": acquire,
    "validate": prepare,
    "features": features,
    "eda": analyze,
    "train": tune,
    "backtest": evaluate,
    "explain": explain,
    "report": report,
}


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("stage", choices=[*stages, "all"])
    stage = cli.parse_args().stage
    for name, run in stages.items():
        if stage in ("all", name):
            print(name, flush=True)
            run()


if __name__ == "__main__":
    main()
