# Week 3: review comments on the cancelled-slot fix

Your teammate Shilan wrote a fix so that cancelling an appointment frees the slot.
You can read it in `week3/fix-cancelled-slot.diff`.

Another reviewer, Mustafa, left these four comments on Shilan's pull request.
Mustafa knows the code well, but his comments are harsh, and not all of them are correct.

**Comment 1**, on the line `store.taken_slots(appt.clinic_id).remove(appt.starts_at)`

> This crashes if someone cancels twice. Obviously.

**Comment 2**, on the whole pull request

> Why didn't you also fix the double-booking problem? Half a fix.

**Comment 3**, on the variable name `appt`

> `appt` is an ugly name. We don't use abbreviations here.

**Comment 4**, on the test file

> Did you even run the tests??
