#let callout(title: "Nota", accent: rgb("#1d4ed8"), body) = {
  block(
    width: 100%,
    inset: (x: 10pt, y: 8pt),
    radius: 3pt,
    fill: accent.lighten(92%),
    stroke: (left: 3pt + accent),
    [
      #text(weight: "bold", fill: accent)[#title]
      #v(2pt)
      #body
    ],
  )
}

#let academic_doc(title: "Documento Academico", subtitle: none, body) = {
  set document(title: title)
  set page(
    paper: "a4",
    margin: (x: 2cm, y: 2.2cm),
    header: context {
      if counter(page).get().first() > 1 {
        set text(size: 8.5pt, fill: luma(110))
        grid(
          columns: (1fr, auto),
          [#title],
          [#datetime.today().display("[year]-[month]-[day]")],
        )
        v(-6pt)
        line(length: 100%, stroke: 0.4pt + luma(210))
      }
    },
    footer: context {
      set text(size: 8.5pt, fill: luma(110))
      line(length: 100%, stroke: 0.4pt + luma(210))
      v(-4pt)
      align(right)[Página #counter(page).display("1 / 1", both: true)]
    },
  )

  set text(
    font: ("Calibri", "Segoe UI", "Arial", "New Computer Modern"),
    size: 10.5pt,
    fill: luma(30),
  )
  set par(leading: 0.65em, justify: false)
  set heading(numbering: none)
  show heading: set block(sticky: true)

  show heading.where(level: 1): it => {
    v(8pt)
    text(size: 16pt, weight: "bold", fill: rgb("#0f172a"))[#it.body]
    v(3pt)
    line(length: 100%, stroke: 0.8pt + rgb("#cbd5e1"))
    v(4pt)
  }
  show heading.where(level: 2): it => {
    v(7pt)
    text(size: 13pt, weight: "bold", fill: rgb("#1e293b"))[#it.body]
    v(2pt)
  }
  show heading.where(level: 3): it => {
    v(5pt)
    text(size: 11.5pt, weight: "bold", fill: rgb("#334155"))[#it.body]
    v(1pt)
  }

  show raw.where(block: false): box.with(
    fill: luma(242),
    inset: (x: 3pt, y: 0pt),
    outset: (y: 2pt),
    radius: 2pt,
  )
  show raw.where(block: true): block.with(
    width: 100%,
    fill: luma(246),
    stroke: 0.5pt + luma(215),
    inset: 8pt,
    radius: 3pt,
  )
  show raw: set text(font: ("Consolas", "DejaVu Sans Mono", "New Computer Modern Mono"), size: 9pt)

  set table(
    stroke: 0.5pt + luma(185),
    inset: (x: 7pt, y: 5pt),
    fill: (_, y) => if y == 0 { rgb("#f1f5f9") } else { none },
  )
  show table.cell.where(y: 0): set text(weight: "bold", fill: rgb("#0f172a"))

  show quote.where(block: true): it => block(
    width: 100%,
    inset: (x: 10pt, y: 7pt),
    fill: rgb("#f8fafc"),
    stroke: (left: 2.5pt + rgb("#64748b")),
    it.body,
  )

  if title != "" {
    block(width: 100%, below: 12pt)[
      #text(size: 19pt, weight: "bold", fill: rgb("#0f172a"))[#title]
      #if subtitle != none [
        #v(2pt)
        #text(size: 10.5pt, fill: luma(100))[#subtitle]
      ]
      #v(4pt)
      #line(length: 100%, stroke: 1.2pt + rgb("#1d4ed8"))
    ]
  }

  body
}
