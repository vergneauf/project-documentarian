import { readFileSync } from 'node:fs';

const contents = readFileSync(process.argv[2], 'utf8');
console.log(contents.split(/\r?\n/).filter(line => line.trim()).length);
