---
title: Text World
layout: default
parent: Worlds
has_children: false
nav_order: 100
---

# Text World

Text World turns text into vectors and vectors into text, mainly for connectionist models of language. Networks can read text from it a token at a time and write text back to it. It can also log information or issue commands in a simulation.

To see Text World in use, try the language model simulations in `Simulations > Language`.

<img src="/assets/images/textWorld.png" alt="Text World reading a short corpus next to a projection plot of the word vectors it has read" style="width:600px;"/>

Create one with `Insert > New world > Text World`{: .ui} or the world button in the toolbar. Load text with `File > Load text...`{: .ui} or type it in.

# Token Embeddings

A [token embedding](https://en.wikipedia.org/wiki/Word_embedding) maps each token (a word, character, or subword) to a vector, which can be sent to a network. It also works in reverse: a vector from a network is turned into the nearest token. Tokens are lowercased, which can affect special characters and emoji.

To make an embedding, use `View > Extract embedding from current text`{: .ui} or the toolbar button, and choose an embedding type and tokenizer. The embedding is built from the unique tokens in the current text, so the text should represent the vocabulary you want to model. Co-occurrence embeddings in particular improve with more text.

## Embedding Types

### One-Hot Encoding

Each token gets its own dimension, with a 1 there and 0 elsewhere, so all tokens are equally different. Simple, but impractical for large vocabularies.

- **Remove stopwords**: Leave out common words such as "the" and "and"
- **Convert all upper case to lower case**

### Co-Occurrence

Tokens that appear in similar contexts get similar vectors, so the vectors capture meaning from how words are distributed in the text.

- **Window size**: How many tokens away to count co-occurrences. Larger windows capture broader topical relations, smaller ones tighter syntactic relations.
- **Bidirectional**: Count context after each token as well as before
- **Use PPMI**: Apply positive pointwise mutual information, which discounts frequent but uninformative co-occurrences. Usually gives better representations.
- **Remove stopwords** and **Convert all upper case to lower case**: As above

### Random

Each token gets a random vector, as a baseline for comparison or a starting point for training.

- **Vector length**: Number of dimensions in each vector. One-hot and co-occurrence embeddings instead have one dimension per token.
- **Distribution**: The [randomizer](../utilities/randomizers) used to generate values
- **Remove stopwords** and **Convert all upper case to lower case**: As above

## Tokenizers

[Tokenization](https://en.wikipedia.org/wiki/Lexical_analysis#Tokenization) splits text into tokens. The tokenizer is chosen when extracting an embedding or in [preferences](#preferences).

### Simple Tokenizer

Splits text into words at spaces and punctuation.

- **Use punctuation**: Keep punctuation marks as tokens
- **Use spaces**: Make spaces, tabs, and newlines tokens
- **Use returns**: Make newlines tokens

### Byte Pair Encoding (BPE)

An experimental tokenizer that learns subword units by repeatedly merging frequent pairs of characters. It can handle unfamiliar words by splitting them into known pieces. See [byte pair encoding](https://en.wikipedia.org/wiki/Byte_pair_encoding). It is trained when an embedding is extracted.

- **Max tokens**: Maximum vocabulary size
- **Min frequency**: Minimum frequency of tokens to keep
- **Max iterations**: Maximum number of merges

# Preferences

Open with `Edit > Preferences`{: .ui}.

- **Auto advance**: Move to the next token on each workspace update, so the text is read in sequence
- **Highlight current token**: Highlight the token being sent through couplings
- **Show token boundaries**: Draw a box around each token, to show how the text was tokenized
- **Tokenizer**: The [tokenizer](#tokenizers) and its settings. Requires that an embedding has been extracted
- **Stop at end**: Stop the workspace at the end of the text. Otherwise reading wraps to the beginning

# Couplings

Text World can send and receive both vectors and text:

- **currentVector**: The current token's vector. A token not in the embedding gives a vector of zeros
- **displayClosestWord**: Receives a vector and shows the nearest token
- **currentToken**: The current token as text
- **addTextAtCursor** and **addTextAtEnd**: Receive text and add it

The `Edit`{: .ui} menu has shortcuts for common couplings:

- **Create TextWorld coupling**: Couple Text World to another component
- **Record token embeddings**: Record the sequence of vectors in a [Data World](dataworld)
- **Couple plots**: Send vectors to a plot, such as a projection plot of the word space

# Menus

- <span id="load-text"></span>`File > Load text...`{: .ui}: Load a `.txt` file
- <span id="find-replace"></span>`Edit > Find / replace...`{: .ui} (<kbd>Cmd/Ctrl+F</kbd>)
- <span id="preferences"></span>`Edit > Preferences`{: .ui}: See [preferences](#preferences)
- `View > Extract embedding from current text`{: .ui} (also in the toolbar)
- <span id="word-embedding-editor"></span>`View > Token embedding editor...`{: .ui} (also in the toolbar): See below

## Token Embedding Editor

Shows the embedding as a table, one row per token and one column per dimension, which can be edited directly. It also has these actions:

- **Extract embedding...**: Make a new embedding from a document
- **View token embedding source**: Show the document the embedding was made from
- **Import csv...** and **Export csv...**: Load or save the embedding as a CSV file, with tokens in the first column
- **Show matrix plot**: Compare the tokens' vectors. See [tables](../utilities/tables#matrix-plot)
- **Plot token embedding**: Plot the tokens in 2D or 3D with PCA
