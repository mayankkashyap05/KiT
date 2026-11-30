"""Train with YAML + typed section.key=value overrides."""
import argparse
from kit_v1.config import Config, get_config
from kit_v1.train.trainer import Trainer


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config")
    parser.add_argument("--preset", default="tiny")
    parser.add_argument("--init-from")
    parser.add_argument("--lora-rank", type=int)
    parser.add_argument("--export-slim", action="store_true")
    parser.add_argument("--device")
    parser.add_argument("overrides", nargs="*")
    args = parser.parse_args(argv)
    cfg = Config.load_yaml(args.config) if args.config else get_config(args.preset)
    cfg.apply_overrides(args.overrides)
    if args.lora_rank is not None:
        cfg.train.lora_rank = args.lora_rank
    if cfg.train.lora_rank < 0:
        parser.error("lora rank must be nonnegative")
    trainer = Trainer(cfg, init_from=args.init_from, device=args.device)
    trainer.run()
    if args.export_slim:
        trainer.save("inference.pt", slim=True)


if __name__ == "__main__":
    main()
