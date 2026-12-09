---
title: Tables
layout: default
parent: Utilities
has_children: false
---

# Tables

Tables display and edit data throughout Simbrain, in dialogs and in [Data World](../worlds/dataworld). Their operations are in the toolbar and the right-click menu, and apply to the selected cells.

# Table Operations

## Import and Export {#import-export}

- **<span id="import-csv">Import csv...</span>**: Import data from a [comma-separated values](https://en.wikipedia.org/wiki/Comma-separated_values) (`.csv`) file. After choosing a file, a dialog shows a live preview of the table next to two options, *First row contains column names* and *First column contains row names*, which start from a guess based on the file. Cells that are empty or not numbers are marked in the preview and imported as 0. OK is disabled when the file's column count does not fit the table.

- **<span id="export-csv">Export csv</span>**: Export to a `.csv` file, with or without row and column names.

## Edit Structure {#edit-structure}

- **<span id="set-rows-columns">Set rows / columns</span>**: Change the table's size. All cells are set to 0.

- **<span id="insert-row">Insert row</span>**: Insert a row above the selected row, or at the bottom.

- **<span id="delete-rows">Delete rows</span>**: Delete the selected rows.

- **<span id="insert-column">Insert column</span>**: Insert a column to the right of the selected column, or at the left.

- **<span id="delete-columns">Delete columns</span>**: Delete the selected columns.

## Edit Values {#edit-values}

- **<span id="fill">Fill</span>**: Fill the selected cells with a value.

- **<span id="zero-fill">Zero fill</span>** (<kbd>z</kbd>): Fill the selected cells with 0.

- **<span id="randomize">Randomize</span>** (<kbd>Cmd/Ctrl+R</kbd>): Randomize the selected cells using the table's [randomizer](randomizers).

- **<span id="edit-randomizer">Edit randomizer</span>**: Choose the distribution used by Randomize.

- **Randomize column**: Randomize the cells in the selected column.

- **Edit column...**: Edit properties of the selected column.

## Visualization and Analysis {#visualization}

- **<span id="boxplot">Boxplots for columns</span>**: Boxplots of each numeric column.

- **<span id="matrix-plot">Show matrix plot</span>**: Compare each pair of rows by correlation, covariance, cosine similarity, Euclidean distance, or dot product, and show the results as a matrix. Compares the selected rows, or all rows if none are selected.

- **<span id="plot-embedding">Plot token embedding</span>**: Project the rows into 2D or 3D with PCA, as labeled points. Useful for word embeddings.

- **Scatter plots**: Show pairwise scatter plots across all columns. Available for tables backed by a data frame.

- **<span id="eigenvalues">Show eigenvalues</span>**: Show the eigenvalues of a square numeric table.

<img src="/assets/images/tableWithComparisons.png" alt="Matrix plot of cosine similarities between word embeddings, with related words such as bus and butterfly scoring high" style="width:400px;"/>
