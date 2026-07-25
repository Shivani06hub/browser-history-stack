\# Browser History using Stack



A simple implementation of browser back/forward navigation using \*\*two stacks\*\* — a classic Data Structures problem.



\## Concept



| Structure       | Purpose                                              |

|-----------------|-------------------------------------------------------|

| `back\_stack`    | Stores previously visited pages (for \*\*Back\*\*)        |

| `forward\_stack` | Stores pages you moved back from (for \*\*Forward\*\*)    |

| `current`       | The page currently open                                |



\*\*Rule:\*\* visiting a \*new\* site clears the `forward\_stack` — just like a real browser.



\## Operations



\- `visit(url)` — go to a new website

\- `back()` — go to the previous website

\- `forward()` — redo, go to the next website (only valid after a `back()`)

\- `current\_site()` — display the current website



\## Example



```

Visit google.com

Visit youtube.com

Visit github.com

Back        -> youtube.com

Back        -> google.com

Forward     -> youtube.com

```



\## Run it



```bash

python3 browser\_history.py

```



\## Time Complexity



All operations (`visit`, `back`, `forward`) are \*\*O(1)\*\* since they only push/pop from stacks.



\## Author



Shivani — B.Tech CSE (Cybersecurity), IPEC, AKTU

