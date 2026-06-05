# Static Site Generator

A lightweight static site generator built in Python.

The project converts Markdown files into HTML pages using a custom Markdown parser and HTML node system. It supports headings, paragraphs, lists, blockquotes, code blocks, links, and images, then generates a complete static website using a reusable HTML template.

## Features

* Markdown to HTML conversion
* Custom HTML node tree implementation
* Recursive page generation
* Static asset copying
* GitHub Pages deployment support
* Unit-tested parsing and conversion logic

## Running Locally

Generate the site and start a local server:

```bash
./main.sh
```

Then open:

```text
http://localhost:8888
```

## Production Build

Build the site for GitHub Pages:

```bash
./build.sh
```

The generated site is written to the `docs` directory and can be hosted using GitHub Pages.

## Technologies Used

* Python
* HTML
* Markdown
* GitHub Pages


