import json, argparse
from .wiring import build_app
from .domain.types import CompileInput

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--user_input", required=True)
    p.add_argument("--redacao_texto")
    p.add_argument("--image_data")
    args = p.parse_args()

    app = build_app()
    out = app.compile(CompileInput(args.user_input, args.redacao_texto, args.image_data))
    print(json.dumps(out.__dict__, ensure_ascii=False, default=str))

if __name__ == "__main__":
    main()
