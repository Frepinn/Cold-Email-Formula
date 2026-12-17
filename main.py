"""Cold Email Formula Any Sales Team Can Send.

Writes the entry to /output/entry.txt for the make.fun judge.
The entry is 993 characters, within the 1,000-character limit:
subject variants, a personalized opener template, one claim with
honest proof, one low-friction call to action, a day-3 follow-up,
and send rules. Blind-round judging: a judge compares entries
pairwise on subject strength, opener personalization, CTA clarity,
follow-up usefulness and carry-over to any product. One constant
text, written verbatim, so every run grades identically.
"""

ENTRY = 'COLD EMAIL ANY PRODUCT (fill [] only; 1 claim, 1 CTA, no fake Re:/FW:, no invented proof)\nSUBJECTS pick 1: "[FirstName], idea for [Company]" / "[Pain] at [Company]?" / "2-min look: [Result] without [Cost]" / "[Trigger] -> [Outcome]"\nOPENER: "Hi [FirstName] — saw [trigger: launch/hiring/post + date]; most [role]s say [pain] costs [time/money] weekly."\nBODY: "We help [similar teams] get [measurable result] by [mechanism, 6 words], without [usual objection]. Proof: [real customer+metric+timeframe; none? offer pilot, never invent]."\nCTA: "Worth 15 min Tue/Wed? Reply \'send\' for a 3-bullet plan for [Company] first — no deck, no pitch unless it helps."\nSIGN: "[Name], [Title], [Company] | [address/proof] | Not relevant? Reply \'no\', I won\'t follow up."\nFOLLOW-UP day 3: "Floating this up, [FirstName]: close the loop, or send the 3 bullets? Either answer helps."\nRULES: personalize line 1 or don\'t send; body <90 words; 1 link max; verify role/company; mobile-preview test; stop on no/bounce.'


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
