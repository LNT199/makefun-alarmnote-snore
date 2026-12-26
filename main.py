"""Print the excuse from Daniel's alarm clock and save it when possible."""

ENTRY = "Ms. Patel, Daniel snoozed me nine times, so when you texted 'where is he?' I sent his 6:18 snore. He'll bring coffee; the standup has already heard him."

print(ENTRY)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(ENTRY)
except OSError:
    pass
