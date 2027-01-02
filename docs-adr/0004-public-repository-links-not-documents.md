# 0004: Hold links to evidence, not the documents

- Status: accepted
- Date: 2027-01-02

## Context

The Watch Catalogue is a public repository of facts about watch movements and parts, each tied to a source. Much of the evidence is factory sheets, shop listings and web pages that belong to other people, and pages change or disappear. Some of the oldest figures in the catalogue came from sources that the public cannot open.

## Decision

A source is recorded as a link to the public page. Where a scanned document or saved page is kept as a copy, it goes in private storage outside the repository. A link to anything private is not stored. Such a source has the location "private, first load", where "first load" is the initial import of existing data.

## Alternatives

- A private repository: documents could be committed, but nobody else could read or check the catalogue.
- Committing the documents: it would republish other people's work.

## Consequences

A reader can follow a public link. Checking a figure against a saved copy needs access to the private storage. A figure whose source is "private, first load" cannot be checked by a reader until a public source is found for it.
