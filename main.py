#!/usr/bin/env python3
"""
Pick an Ending -- an elevator explains a small, deliberate delay.

I am the elevator, and I am usually very good at my job.
I go up when I am asked to go up.
I go down when I am asked to go down.
I open my doors with a soft ding and no opinion at all.
That neutrality is the whole contract of a building lift.
You step in with your groceries, your arguments, your silence.
I carry all of it one floor at a time and say nothing.
This week, though, the couple in 4B tested that contract.
Twice -- not once, twice -- they rehearsed their breakup in me.
Rehearsed is the exact word, because neither time was final.
The first time she said the leaving line too early.
He asked for a pause, like a director stopping a scene.
She laughed, reset her face, and started the line again.
The second time he tried a colder voice for his reply.
She shook her head and told him to sound less rehearsed.
That sentence, inside my small metal box, nearly broke me.
They were practicing an ending the way actors practice a play.
Every floor button they pressed bought them another draft.
Between the lobby and four, whole futures were negotiated.
Maybe they would stay together and repaint the kitchen.
Maybe one of them would take the spare room key back.
Maybe the cat, mentioned in both versions, chose neither.
I listened to all of it because listening is my architecture.
My cables hum, my counterweight rises, my doors keep secrets.
But a rehearsal needs a stage manager eventually.
Someone has to call places, or the scene never lands.
So on the third ride I made an executive decision.
I parked between floors -- gently, safely, unmistakably.
No alarm, no drama, just a pause in the vertical story.
The lights stayed warm and the fan kept its quiet rhythm.
In that suspended half-floor, they could not exit mid-line.
There was no hallway to storm into for punctuation.
There was no front door to slam for a closing beat.
They had to look at each other instead of the floor numbers.
That is where the punchline lives: in the second half.
The first half is only setup -- a couple, a rehearsal, a lift.
The second half is my confession that I intervened.
I parked between floors until they picked an ending.
Not my ending, note; I am an elevator, not a therapist.
Their ending, whichever draft finally sounded true to them.
If they stay, I will carry their groceries up happily.
If they split, I will carry the boxes down without comment.
Either way, a chosen ending beats a twice-rehearsed one.
People think delays are always a mechanical failure.
Sometimes a delay is just a witness refusing a third take.
My excuse, then, is simple and a little bit theatrical.
I was not broken; I was holding the scene still.
Between floors is the only honest place for a decision.
Up is a promise, down is a promise, between is a question.
I asked the question by stopping, and I waited for an answer.
That is why the ride took longer than the building expected.
Blame the couple in 4B, blame the rehearsals, blame me.
I would do it again before I carried a third draft.
"""

import os

# The entry text is kept inline, exactly as it must be written.
# One sentence carries the whole joke, so nothing may drift.
# The first clause names the couple and the twice-rehearsed breakup.
# The second clause gives the elevator its quiet intervention.
# Parking between floors is funnier than any alarm or breakdown.
# It is a pause with intent, not a failure with sparks.
# A held elevator is a stage manager with cables and patience.
# The couple gets no hallway exit until the draft becomes a decision.
# The output directory comes from the environment, as required.
# The file name is entry.txt, and a single newline ends it.

def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    text = "The couple in 4B rehearsed their breakup in me twice this week, so I parked between floors until they picked an ending."
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
