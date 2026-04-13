#set page(
  paper: "a4",
  margin: (
    x: 22mm,
    y: 24mm,
  ),
)

#set par(
  justify: true,
  leading: 0.72em,
)

#set text(
  lang: "es",
  region: "ES",
  font: (
    "Libertinus Serif",
    "New Computer Modern",
    "DejaVu Serif",
  ),
  size: 10.8pt,
)

#set heading(
  numbering: none,
)

#let doc-metadata(meta) = {
  set document(
    title: meta.pdf-title,
    author: meta.full-name,
  )
}

#let smallcaps-label(body) = text(9.2pt, weight: "semibold", body)

#let value-list(xs) = {
  if xs.len() == 0 {
    [No consta.]
  } else {
    let parts = ()
    for item in xs {
      parts.push([#item])
    }
    parts.join([; ])
  }
}

#let info-row(label, value) = {
  grid(
    columns: (3.3cm, 1fr),
    column-gutter: 8pt,
    row-gutter: 3pt,
    [#smallcaps-label(label)],
    [#value],
  )
}

#let maybe-info-row(label, value) = {
  if value == none {
    []
  } else if value == "" {
    []
  } else if value == [No consta.] {
    []
  } else {
    info-row(label, value)
  }
}

#let section-title(body) = block(
  above: 1.15em,
  below: 0.55em,
  text(11.4pt, weight: "bold", body),
)

#let request-template(meta: (:), body) = context {
  doc-metadata(meta)

  set page(
    header: align(right)[
      #text(8.5pt, fill: luma(85%))[
        Anexo · Art. 15 RGPD
      ]
    ],
    footer: align(center)[
      #text(8.5pt, fill: luma(75%))[
        #counter(page).display()
      ]
    ],
  )

  block(
    below: 1.2em,
    [
      #align(center)[
        #text(13.8pt, weight: "bold")[#meta.title]
      ]

      #if meta.subtitle != none and meta.subtitle != "" [
        #v(0.35em)
        #align(center)[
          #text(10.8pt, style: "italic", fill: luma(35%))[#meta.subtitle]
        ]
      ]

      #v(1.1em)

      #info-row([Responsable del tratamiento], [
        #meta.controller-name \
        #meta.controller-office \
        #meta.controller-address
      ])

      #v(0.45em)

      #info-row([Solicitante], [
        #meta.full-name \
        #meta.primary-id-kind #meta.primary-id-number \
        #meta.email
      ])
    ],
  )

  body
}
