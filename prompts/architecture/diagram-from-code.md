---
title: Diagram from code
use_when: You need an accurate architecture diagram.
inputs: [scope, question]
---

Draw a Mermaid diagram of {{scope}} that answers this question: {{question}}

Read the code, configuration and deployment files first. Do not draw from the README alone.

At most 12 boxes. Quote every label. Label every arrow with a verb and a protocol. Show systems we do not own in a different style.

Under the diagram, list the file that proves each box and arrow, and mark the ones you inferred. If the code contradicts existing diagrams or docs, tell me.
