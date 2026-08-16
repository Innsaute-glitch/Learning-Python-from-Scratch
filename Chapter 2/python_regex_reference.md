# Python Regex — Complete Reference
*Compiled from a full working session with doubt solving and stuff. Ordered beginner → advanced. Every example here was actually run and verified, not guessed.*

---
## 1. The Absolute Basics

### 1.1 The `re` module

```python
import re
re.search(pattern, string)
```

`re.search()` scans through the string looking for the pattern *anywhere*. Returns a **match object** if found, `None` otherwise.

```python
re.search('bay', 'Bombaywala')
# <re.Match object; span=(3, 6), match='bay'>
```

`.span()` gives the (start, end) position of the match within the string.

### 1.2 Metacharacters

Special characters regex uses to build patterns:

```
[ ] . ^ \ * + ? { } | ( ) $
```

If you want to match one of these *literally*, escape it with `\`:  `\.` matches an actual period, `\$` matches an actual dollar sign, etc.

### 1.3 Character classes — matching *one* character from a set

| Pattern | Means |
|---|---|
| `[abc]` | a, b, or c |
| `[^abc]` | anything **except** a, b, c (`^` inside `[]` = negation) |
| `[a-z]` | any lowercase letter (range) |
| `[a-zA-Z0-9]` | letter or digit |

```python
re.search('[hb]owl', 'howler')   # matches — h or b followed by 'owl'
re.search('[^0-9]', 'Zebra')     # matches — first char that isn't a digit
```

### 1.4 Shorthand character classes

| Shorthand | Equivalent to | Meaning |
|---|---|---|
| `\d` | `[0-9]` | any digit |
| `\D` | `[^0-9]` | any non-digit |
| `\s` | `[ \t\n\r]` | any whitespace |
| `\S` | `[^ \t\n\r]` | any non-whitespace |
| `\w` | `[a-zA-Z0-9_]` | any "word" character |
| `\W` | `[^a-zA-Z0-9_]` | any non-word character |

**Rule of thumb:** if you're typing `[0-9]`, stop and write `\d` instead. Shorter, same result.

`.` (a bare dot) matches **any character except a newline**.

### 1.5 Repetition qualifiers ("quantifiers")

| Symbol | Means |
|---|---|
| `*` | 0 or more |
| `+` | 1 or more |
| `?` | 0 or 1 |
| `{m}` | exactly m |
| `{m,n}` | between m and n |

Special cases of `{m,n}`:
- `{,n}` → m is assumed to be 0
- `{m,}` → n is assumed to be infinite (≥ m)
- `{,}` → same as `{0,}`, i.e. same as `*`

### 1.6 Anchors — *where* in the string

| Pattern | Means |
|---|---|
| `^` | start of the string |
| `$` | end of the string |

```python
re.search('^Ram', 'Ramrod')          # matches — starts with Ram
re.search('^Ram', 'Memory - Ram')    # None — doesn't start with Ram
re.search('pur$', 'Jabalpur')        # matches — ends with pur
```

### 1.7 Grouping and alternation

`( )` groups a sub-pattern together — lets you apply a quantifier to *multiple characters* as a unit, not just one.

`|` means OR (alternation), almost always used inside a group.

```python
re.search('(fun[cd])+', 'function')
# group is "fun" + (c or d) → matches "func", + means repeat the WHOLE group 1+ times
# → matches 'func'
```

---

## 2. Word Boundaries — `\b`

**Common misconception: `\b` is NOT "whitespace."** It's a zero-width position marker that fires at the transition between a `\w` character (word char) and a `\W` character (non-word char) — or at the very start/end of the string.

```python
re.findall(r'\bcat\b', 'cat, cats, category, con-cat-enate')
# → ['cat', 'cat']    (matches the standalone word AND the one after a hyphen,
#                       skips 'cats' and 'category' because a letter follows directly)
```

Punctuation, hyphens, and string edges all count as boundaries — not just spaces.

---

## 3. Greedy vs Lazy Quantifiers

`?` means two **completely different things** depending on where it's used — this is the single biggest source of confusion in regex syntax:

- **Standalone**, right after a token → quantifier meaning "0 or 1."
- **Tacked onto another quantifier** (`*?`, `+?`, `{m,n}?`) → modifier meaning **lazy**: match as *few* characters as possible instead of the default greedy "as many as possible."

```python
re.search(r'a.*b',  'a1b2b3b')   # greedy → 'a1b2b3b'  (grabs everything, only backs off if forced)
re.search(r'a.*?b', 'a1b2b3b')   # lazy   → 'a1b'       (stops at the very first possible match)
```

Classic use case: scraping tag-like content. `<.+>` on `<a><b>` greedily matches the *whole* `<a><b>` as one chunk. `<.+?>` correctly stops and gives you just `<a>`.

---

## 4. Groups, In Depth

`( )` does two jobs simultaneously:

1. **Scoping** — lets a quantifier or `|` apply to a sequence, not just one character.
2. **Capturing** — remembers what matched inside, retrievable afterward.

```python
m = re.search(r'(\d{4})-(\d{2})-(\d{2})', 'date: 2026-08-12')
m.group(0)   # '2026-08-12'  ← whole match
m.group(1)   # '2026'
m.group(2)   # '08'
m.group(3)   # '12'
m.groups()   # ('2026', '08', '12')
```

| Syntax | What it is |
|---|---|
| `(re)` | capturing group |
| `(?:re)` | **non-capturing** group — basically what not to capture seperately. For example (?:[./]\d+)? says that there might be only ONE (by ? symbol) optional tail behind an integer give (tail like /2 or .2234). So basically, if there is - then don't capture it seperately. |
| `(?P<name>re)` | named group — retrieve with `.group('name')` instead of a number |

Use `(?:...)` when you need the grouping behavior but don't actually care about extracting that piece.

---

## 5. The Full `re` Module Toolkit

The book only ever showed `re.search()`. Here's everything else:

| Function | Does what |
|---|---|
| `re.search(pat, s)` | anywhere in the string, first match |
| `re.match(pat, s)` | **only at the start** of the string |
| `re.fullmatch(pat, s)` | the **entire string** must match, nothing left over |
| `re.findall(pat, s)` | **all** matches, as a list of strings |
| `re.finditer(pat, s)` | all matches, as match objects (gives you `.span()` per hit) |
| `re.sub(pat, repl, s)` | find-and-replace |
| `re.split(pat, s)` | split a string using a *pattern* as the delimiter |
| `re.compile(pat)` | precompile a pattern for reuse (performance, when reusing the same pattern many times) |

```python
re.match(r'bay', 'Bombaywala')        # None — 'bay' isn't at position 0
re.fullmatch(r'\d{6}', '440010')      # matches
re.fullmatch(r'\d{6}', '440010x')     # None — extra char breaks it
re.findall(r'\d+', 'room 4, floor 12, block 9')   # ['4', '12', '9']
```

### `re.sub` with backreferences

```python
re.sub(r'\d+', '#', 'room 4, floor 12')            # 'room #, floor #'
re.sub(r'(\w+)@(\w+)', r'\2@\1', 'user@domain')    # 'domain@user'  ← \1 \2 refer to captured groups
```

### `re.split` vs `str.split`

`str.split(',')` only handles a fixed, literal delimiter. `re.split` handles a *pattern*:

```python
re.split(r'[,;]\s*', 'apples, oranges;bananas,  grapes')
# → ['apples', 'oranges', 'bananas', 'grapes']
# handles mixed comma/semicolon AND inconsistent spacing, one rule
```

### Flags

```python
re.search(r'ram', 'RAM', re.IGNORECASE)             # case-insensitive
re.findall(r'^\w+', 'line1\nline2', re.MULTILINE)   # ^ matches after every \n, not just string start
re.search(r'a.b', 'a\nb', re.DOTALL)                # forces '.' to also match newlines
```

---

## 6. Lookaround — checking context WITHOUT consuming it

The book skipped this entirely, and it's a major gap. Lookaround asserts something about surrounding text without including it in the actual match.

| Pattern | Name | Means |
|---|---|---|
| `(?=...)` | lookahead | must be followed by ... |
| `(?!...)` | negative lookahead | must NOT be followed by ... |
| `(?<=...)` | lookbehind | must be preceded by ... |
| `(?<!...)` | negative lookbehind | must NOT be preceded by ... |

```python
re.findall(r'\d+(?=px)', '10px 20em 30px')       # ['10', '30'] — 'px' isn't captured, just checked
re.findall(r'(?<=\$)\d+', 'cost is $50 not 50')  # ['50']       — '$' isn't captured, just checked
```

**Why not just use `\b`?** `\b` only distinguishes word-char vs non-word-char — it can't express arbitrary conditions like "not specifically a digit, or specifically these three symbols." Lookaround is *programmable*; `\b` is a fixed rule.

---

## 7. Backreferences inside the pattern itself

Not just in `sub()` — you can reference an earlier group later in the *same* pattern to demand a repeat:

```python
re.search(r'(\w+) \1', 'hello hello world')   # matches 'hello hello' — same word twice in a row
```

---

## 8. Raw strings — `r'...'`

Nothing to do with regex syntax itself — it's a **Python string** feature. Normally, backslash is an escape character inside Python strings:

```python
'\n'   # → an actual newline
'\d'   # → Python doesn't recognize this escape, keeps it as-is (works, but fragile/inconsistent)
```

Since regex relies heavily on backslash sequences (`\d`, `\w`, `\s`...), you tell Python to leave backslashes alone entirely with the `r` prefix:

```python
r'\d'   # → literally the two characters: \ and d
r'\n'   # → literally backslash-n, NOT a newline
```

**Always use `r'...'` for regex patterns.**

---

## 9. Backslash (`\`) vs Forward Slash (`/`) — common mix-up

**Newline is `\n`. It is never `/n`.** Forward slash has no special escaping meaning in Python or in regex — it's just an ordinary character, same status as any letter.

```python
'a\nb'   # → actual newline
'a/nb'   # → literally the four characters a / n b, nothing special
```

**Backslash is the one and only escape character**, in both Python strings and regex:

| Context | Backslash does |
|---|---|
| Python strings | `\n` `\t` `\\` `\'` etc. |
| Regex | `\d` `\w` `\s` `\b` `\.` `\$` etc. |

Forward slash's *actual* special job (unrelated to escaping): in **JavaScript/Perl**, regex patterns are wrapped in slashes as delimiters, like `/pattern/` — analogous to Python wrapping strings in quotes. Python doesn't do this; you just pass a plain (raw) string to `re.search()` etc. Slash is also used as a path separator in URLs/Unix file paths — a third, unrelated use. None of these three uses share any logic with each other.

---

## 10. "Replace everything EXCEPT ___"

There's no dedicated "except" syntax — it always comes down to one of these:

**Option A — don't regex the exception, slice it out** (best when the exception is a fixed position):

```python
s = 'Trusted Tigers Tore Towels'
result = s[0] + re.sub('T', 't', s[1:])
# → 'Trusted tigers tore towels'
```

**Option B — negative lookbehind for start-of-string** (pure regex):

```python
result = re.sub(r'(?<!^)T', 't', s)
# → 'Trusted tigers tore towels'
```
`(?<!^)` = "not immediately preceded by the start-of-string anchor," i.e. "not position 0."

**Option C — callback function** (for exceptions too complex to express as a single condition):

```python
def replacer(m):
    return m.group() if m.start() == 0 else m.group().lower()

result = re.sub(r'T', replacer, s)
```
`re.sub`'s replacement argument can be a **function**, called once per match. `m.start()` gives the match position, `m.group()` the matched text — write arbitrary logic to decide what happens. Use this when protecting multiple/conditional positions, e.g. `{0, 8}`.

---

## 11. Worked Example — extracting `$` amounts while excluding "codes"

Problem: from a messy string, extract numbers attached to `$` (in either order, with optional whitespace/hyphen between them) while excluding things that only *look* like money but are actually codes (digits or `+ / #` symbols glued directly onto the pairing).

```python
pattern = r'(?<![\d#/+])\$\s*-?\s*(\d+)(?![\d#/+])|(?<![\d#/+])(\d+)\s*-?\s*\$(?![\d#/+])'
```

**Two branches joined by `|`** (mirror images — `$` first, or number first):

| Token | Job |
|---|---|
| `(?<![\d#/+])` | negative lookbehind — character before the match must NOT be a digit or `# / +` |
| `\$` | literal dollar sign (escaped — bare `$` is the end-of-string anchor) |
| `\s*-?\s*` | flexible junction: optional whitespace, optional single hyphen, optional whitespace |
| `(\d+)` | the actual number, captured |
| `(?![\d#/+])` | negative lookahead — character after the match must NOT be a digit or `# / +` |

Only one branch fires per match, so extraction needs `or` to pick whichever group isn't `None`:

```python
matches = [int(m.group(1) or m.group(2)) for m in re.finditer(pattern, s)]
```

**Why lookaround was the right call:** `\b` can't express "not specifically a digit, or specifically these symbols" — it only knows word-char vs non-word-char, and digits ARE word characters, so `\b` can't tell `50$3` (code) apart from `50$` (money). Lookaround lets you write that custom condition directly.

---

## 12. When NOT to use regex at all

Regex costs readability and performance. If a plain string method does the job, use it:

| Situation | Use instead of regex |
|---|---|
| Check if substring exists | `'bay' in s` |
| Split on a fixed delimiter | `s.split(',')` |
| Prefix/suffix check | `s.startswith('Ram')` / `s.endswith('pur')` |

Save regex for genuinely pattern-shaped problems — validation, extraction, anything with variable structure. Reaching for regex out of habit when a one-line string method would do is a sign you haven't stopped to think about the actual problem shape.

---

## Quick-reference cheat sheet

```python
r'^\d{6}$'                          # exactly a 6-digit PIN, whole string
r'\w+@\w+\.\w+'                     # crude email match
r'^\+?\d{10,15}$'                   # phone number, optional leading +
r'https?://\S+'                     # a URL
r'\b\d{4}-\d{2}-\d{2}\b'            # ISO date, YYYY-MM-DD
```
NOTE: [...] matches ONE character from a set; | matches entire alternative patterns of ANY length — use | whenever an option is more than one character (e.g. "dot followed by digit" needs |\.\d, not [(.\d)]).
