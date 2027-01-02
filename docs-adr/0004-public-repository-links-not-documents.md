# 0004: Hold links to evidence, not the documents

- Status: accepted
- Date: 2027-01-02

## Context

The repository is public. Much of the evidence is factory sheets and pages that belong to others.

## Decision

Sources are recorded as links. Scanned documents and saved pages are kept outside the repository. Links to private chats and files are not stored; those sources read "private, first load".

## Alternatives

- A private repository: no public catalogue.
- Commit the documents: publishes other people's work.

## Consequences

Checking a claim against a saved copy needs access to the storage outside the repository.
