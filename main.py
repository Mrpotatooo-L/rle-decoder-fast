import re,sys
PAIR_PATTERN=re.compile(rb"([a-z])(\d+)")
def decode(payload):
    return b"".join(letter*int(count) for letter,count in PAIR_PATTERN.findall(payload))
def main():
    sys.stdout.buffer.write(decode(sys.stdin.buffer.read()))
if __name__=="__main__":
    main()
