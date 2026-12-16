# simple-paper-blocks

A package adding typical elements of scientific papers in the style of LaTeX:

- Abstract (`.abstract`)
- Titled, numerable blocks:
  - Definitions (`.definition`)
  - Lemmas (`.lemma`)
  - Theorems (`.theorem`)
  - Proofs (`.proof`)
  - Custom titled blocks (`.namedparagraph`)

Labels are localized automatically to the document language set via `.doclang`. Currently supported out of the box are Chinese, English, French, German, Italian, Japanese, Polish, Portuguese, Russian, Ukrainian. See [Localization](#localization) to manually add a new language.

## Abstract

`.abstract` displays an abstract with a centered title:

```markdown
.abstract
    This is my *abstract*! Here goes the summary of the document.
```

![Abstract](https://github.com/quarkdown-labs/atoms/blob/main/simple-paper-blocks/1.0.0/__images/abstract.png?raw=true)

To align the title differently, pass `alignment` as `start`, `center`, or `end`:

```markdown
.abstract alignment:{start}
    This is my *abstract*!
```

![Abstract with start-aligned title](https://github.com/quarkdown-labs/atoms/blob/main/simple-paper-blocks/1.0.0/__images/abstract-start-aligned.png?raw=true)

## Titled blocks

Create definitions, lemmas, theorems, and proofs using `.definition`, `.lemma`, `.theorem`, and `.proof`:

```markdown
.definition
    Let $ \Delta x $ be an object's change in position over a time interval $ \Delta t $,
    then the average velocity is defined as $ v = \frac {\Delta x} {\Delta t} $.
```

![Definition](https://github.com/quarkdown-labs/atoms/blob/main/simple-paper-blocks/1.0.0/__images/definition.png?raw=true)

You can also define custom titled blocks via `.namedparagraph {name} tag?:{...} {content}`.

### Custom title suffix

The default title suffix is `.` (dot) and can be customized via `.paperblocksuffix {suffix}`:

```markdown
.paperblocksuffix {:}
```

![Custom block suffix](https://github.com/quarkdown-labs/atoms/blob/main/simple-paper-blocks/1.0.0/__images/custom-suffix.png?raw=true)

### Numbering

Blocks are numbered automatically when a `.numbering` format is set for their plural key (`definitions`, `lemmas`, `theorems`, `proofs`):

```markdown
.numbering
    - definitions: 1.a
    - lemmas: i

.definition
    First definition.

.lemma
    First lemma.

.definition
    Second definition.
```

![Numbered blocks](https://github.com/quarkdown-labs/atoms/blob/main/simple-paper-blocks/1.0.0/__images/numbered-blocks.png?raw=true)

### End-of-proof

Proofs end with a QED symbol (default `∎`):

```markdown
.theorem
    Statement of the theorem.

.proof
    Proof of the theorem.
```

![Proof with end character](https://github.com/quarkdown-labs/atoms/blob/main/simple-paper-blocks/1.0.0/__images/proof.png?raw=true)

Customize the end-of-proof symbol via `.proofend {string}`:

```markdown
.proofend {Q.E.D.}
```

![Proof character customization](https://github.com/quarkdown-labs/atoms/blob/main/simple-paper-blocks/1.0.0/__images/proof-custom-end.png?raw=true)

## Further customization

You can customize the styling or layout of individual blocks (or all titled blocks at once via `.namedparagraph`) using [`.extend`](https://quarkdown.com/wiki/extending-functions):

```markdown
.extend {theorem}
    .container background:{#f0f4ff} padding:{8px}
        .super
```

## Localization

Block titles are looked up from the `simple-paper-blocks` [localization table](https://quarkdown.com/wiki/localization), using the keys `abstract`, `definition`, `lemma`, `proof`, and `theorem`.

You can override existing labels or add a new language:

```markdown
.doclang {English}
.include {@atoms/simple-paper-blocks:1.0.0}

.localization {simple-paper-blocks} merge:{yes}
    - English
        - abstract: Summary
        - theorem: Claim
```
