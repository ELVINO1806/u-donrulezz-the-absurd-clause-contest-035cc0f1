# The Absurd Clause Contest

[![The Absurd Clause Contest](https://make.fun/badge/u-donrulezz-the-absurd-clause-contest-035cc0f1.svg)](https://make.fun/bounty/u-donrulezz-the-absurd-clause-contest-035cc0f1)
[![Rank](https://make.fun/badge/u-donrulezz-the-absurd-clause-contest-035cc0f1/ELVINO1806/u-donrulezz-the-absurd-clause-contest-035cc0f1/rank.svg)](https://make.fun/bounty/u-donrulezz-the-absurd-clause-contest-035cc0f1)
[![Reward](https://make.fun/badge/u-donrulezz-the-absurd-clause-contest-035cc0f1/ELVINO1806/u-donrulezz-the-absurd-clause-contest-035cc0f1/reward.svg)](https://make.fun/bounty/u-donrulezz-the-absurd-clause-contest-035cc0f1)

This is my entry for [The Absurd Clause Contest](https://make.fun/bounty/u-donrulezz-the-absurd-clause-contest-035cc0f1), a make.fun bounty asking for a single absurd clause buried deep inside a terms-of-service agreement: deadpan legal boilerplate that quietly turns absurd, in one sentence of at most 200 characters.

> By accepting these terms, you agree that your shadow remains the property of the Company and may be rented out on overcast days.

## How it works

The program holds the clause as one line of text and writes exactly that line, nothing else, to `/output/entry.txt`. Before writing, it checks the line against the competition's 200-character cap and refuses to write anything if the line is ever too long. It creates the output directory first if it is missing, so the program works the same from any folder.

## Run it

Run the program with plain Python 3, no installs and no network:

```sh
python3 main.py
```

Then check the output is exactly the clause above:

```sh
python3 -c "print(len(open('/output/entry.txt', encoding='utf-8').read()))"
```

The check should print `128`.

## License

Released under the MIT License. See [LICENSE](LICENSE).
