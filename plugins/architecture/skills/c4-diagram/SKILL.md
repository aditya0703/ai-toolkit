---
name: c4-diagram
description: Use when the user wants an architecture diagram that lives in Markdown, a system context, container, component, sequence or data flow view, or when existing diagrams are unreadable or out of date. Writes C4-style Mermaid from the real code. For cloud vendor icons as an image use arch-diagram.
license: MIT
metadata:
  source: original
---

# C4 diagram

One diagram answers one question for one reader. If it needs a legend longer than three lines, it is two diagrams.

## Pick the view

| Reader asks | View | Shows |
|---|---|---|
| What is this and who uses it? | Context | The system as one box, people, external systems |
| What runs, and how do parts talk? | Container | Apps, services, stores, queues, with protocols |
| What is inside this service? | Component | Modules and their dependencies |
| What happens when I click? | Sequence | One request over time, including the failure |
| Where does the data go? | Data flow | Stores, movements, trust boundaries |

Start with context and container. Draw a component view only for the part people keep getting wrong.

## Steps

1. Read the code, deploy files and configuration. Do not draw from memory or from an old diagram.
2. List the elements with their evidence: a path, a manifest, a config key.
3. Draw at most about 12 boxes. Group the rest.
4. Label every arrow with a verb and a protocol: "reads orders, SQL". An arrow without a label is a question.
5. Mark what you assumed.
6. Render it and look. Fix crossings and clipped labels.

## Pattern

```mermaid
flowchart LR
  user(["Agent"]):::person
  subgraph sys["Claims system"]
    web["Web app<br/>React"]
    api["Claims API<br/>Python"]
    db[("Claims DB<br/>Postgres")]
    q[["Jobs<br/>SQS"]]
  end
  policy["Policy system<br/>customer-owned"]:::ext
  user -->|"files claim, HTTPS"| web
  web -->|"JSON, HTTPS"| api
  api -->|"reads and writes, SQL"| db
  api -->|"queues checks"| q
  api -->|"looks up policy, SOAP"| policy
  classDef person fill:#e8f0fe,stroke:#3b5bdb,color:#111
  classDef ext fill:#f1f3f5,stroke:#868e96,color:#111,stroke-dasharray:4 3
```

Quote every label. Use `<br/>` for a second line. Keep node IDs short and plain. Avoid the word `end` as an ID, because it breaks the parser.

## Keep it true

- Store the source next to the code it describes.
- Add a line under it: what it was checked against and when.
- Change it in the same pull request as the architecture.
