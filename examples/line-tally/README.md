# line-tally

Count the nonblank lines in a UTF-8 text file. From the directory containing
`tally.mjs`, run this example with Node.js 22 or later.

```sh
printf 'Buy coffee\n\n   \nBook train\n' > checklist.txt
node tally.mjs checklist.txt
```

The command prints `2`. Both the empty line and the line containing only spaces
are skipped. To count another file, pass its path as the argument.
