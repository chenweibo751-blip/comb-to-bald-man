# Sell a Comb to a Bald Man in One Line: a sunbed sold to a vampire.
# The mismatch is lethal (sun kills vampires), played dead straight as a
# real offer: the thing and an explicit price up front, a sales promise in
# the middle, and the laugh landing in the last few words (a tan to match
# the cape). An unexpected pair, not the comb and the bald man retold.
# Paths come from the harness env vars, falling back to /input and /output.
import os

LINE = "Sunbeds for vampires, $19.99 a session \u2014 walk in pale, walk out glowing, with a tan to match your cape."

def _validate(line):
    # The gate the sealed scorer enforces: UTF-8 text of 1 to 199
    # characters, not only white space, on a single line. Fail loudly
    # here rather than shipping an entry the gate would refuse.
    if not line or line.strip() == "":
        raise SystemExit("entry must not be empty or only white space")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > 199:
        raise SystemExit("entry is %d characters, over the 199 limit" % len(line))

def main():
    _validate(LINE)
    # This task ships no inputs; the input dir is read only to honour the harness contract.
    _in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
