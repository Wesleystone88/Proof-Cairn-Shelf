# Ideas: dated before they are shown

Some ideas for the shelf are written down before they are ready to share.
This folder lets us prove later when an idea was written, without showing
it early. It uses the same trick as the blind round: publish a fingerprint
now, reveal the thing later.

## How it works

1. Write the idea up in a file kept **outside this repo** (for example in
   `D:\rh-private\ideas\`), so it can't be committed by accident.
2. Record its fingerprint:

       python tools/idea_stamp.py stamp D:\rh-private\ideas\my-idea.md --label "idea about speed"

   This adds one row to [LEDGER.md](LEDGER.md): the date, a short public
   label and the file's sha256. The label should say what area the idea is
   in, not what the idea is.
3. Commit and push `ideas/LEDGER.md`. The date is now public on GitHub. For
   a second, independent date, post the fingerprint on X as well.
4. **Don't change the private file afterwards.** Any change, even one space
   or a different line ending, gives a different fingerprint. To improve the
   idea, write a new version and stamp that too.
5. When it's time to share, reveal it:

       python tools/idea_stamp.py reveal D:\rh-private\ideas\my-idea.md

   This copies the file into `ideas/revealed/` and links it from its row.

## How anyone can check a row

The fingerprint is plain sha256 of the file's exact bytes, so no special
tool is needed:

- Linux or macOS: `sha256sum FILE`
- Windows: `certutil -hashfile FILE SHA256`, or in PowerShell `Get-FileHash FILE`

If the output matches a row, that file existed when the row was published.
`python tools/idea_stamp.py check FILE` does the same lookup. The repo's
`.gitattributes` keeps every file's bytes exactly as committed on every
system, so a revealed file checked out on Windows or Linux gives the same
fingerprint.

## What this does and doesn't do

It shows **when** something was written down. It doesn't stop anyone from
having the same idea, and it isn't a patent or a copyright registration. A
git commit's own date can be set by whoever makes it; the date GitHub
receives the push, and the post on X, are the stronger records.
