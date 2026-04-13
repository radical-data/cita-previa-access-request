#import "lib/theme.typ": request-template
#import "lib/defaults.typ": defaults
#import "data.typ": user
#import "lib/request.typ": request-body

#let meta = defaults + user

#show: doc => request-template(
  meta: meta,
  doc,
)

#request-body(meta)
