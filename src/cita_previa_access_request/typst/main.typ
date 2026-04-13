#import "lib/theme.typ": request-template
#import "data.typ": user
#import "lib/request.typ": request-body

#show: doc => request-template(
  meta: user,
  doc,
)

#request-body(user)
