#import "theme.typ": section-title, value-list, maybe-info-row

#let request-body(meta) = [
  D./D.ª *#meta.full-name*, mayor de edad, con *#meta.primary-id-kind #meta.primary-id-number*, y
  correo electrónico *#meta.email*, formula el presente anexo en relación con su
  solicitud de ejercicio del derecho de acceso conforme al artículo 15 del
  Reglamento (UE) 2016/679.

  La presente solicitud de ejercicio del derecho de acceso se dirige
  específicamente al tratamiento *#meta.treatment-name* de la
  *#meta.controller-name*, cuyo responsable figura en el Inventario de
  Actividades de Tratamiento del Ministerio del Interior como la
  *#meta.controller-office*, con domicilio en *#meta.controller-address*.

  La solicitud se refiere al tratamiento de mis datos personales en relación
  con la gestión de cita previa y, en particular, respecto de los registros
  vinculados a mis identificadores personales y a la cita que se indica a
  continuación.

  #if "appointment-code" in meta and meta.appointment-code != "" [
    En particular, entre los registros respecto de los cuales solicito acceso,
    consta al menos la cita con número de justificante *#meta.appointment-code*,
    correspondiente al trámite *#meta.appointment-tramite*, en la oficina
    *#meta.appointment-office*, con fecha *#meta.appointment-date* a las
    *#meta.appointment-time*.
  ]

  #section-title([Datos para la identificación de la información])

  A efectos de identificación de la información solicitada, indico que los datos
  personales y de contacto que he utilizado o podido utilizar en relación con dicho
  sistema son los siguientes:

  #v(0.5em)

  #maybe-info-row([Nombre y apellidos], meta.full-name)
  #maybe-info-row([Documento identificativo principal], [#meta.primary-id-kind #meta.primary-id-number])
  #maybe-info-row([Documentos identificativos utilizados], value-list(meta.ids-used))
  #maybe-info-row([Correo(s) utilizado(s)], value-list(meta.emails-used))
  #maybe-info-row([Teléfono(s) utilizado(s)], value-list(meta.phones-used))
  #maybe-info-row([Justificante de cita], meta.appointment-code)
  #maybe-info-row([Trámite], meta.appointment-tramite)
  #maybe-info-row([Fecha y hora de la cita], [#meta.appointment-date #meta.appointment-time])
  #maybe-info-row([Oficina de la cita], meta.appointment-office)
  #maybe-info-row([Referencias de cita], value-list(meta.appointment-refs))
  #maybe-info-row([Oficinas relacionadas], value-list(meta.related-offices))
  #maybe-info-row([Procedimientos relacionados], value-list(meta.related-procedures))

  #section-title([Información solicitada])

  Solicito que se me facilite, en *formato electrónico*, el acceso a mis datos
  personales tratados en el marco del tratamiento *#meta.treatment-name* y a la
  información prevista en el artículo 15 RGPD, en particular:

  + *Confirmación* de si se están tratando o se han tratado mis datos personales
    en relación con dicho tratamiento.
  + *Copia de todos mis datos personales* tratados en el marco de dicho
    tratamiento.
  + Los *fines del tratamiento*.
  + Las *categorías de datos personales* tratadas.
  + Los *destinatarios o categorías de destinatarios* a quienes se hayan
    comunicado o se prevea comunicar mis datos, incluyendo, en su caso,
    encargados del tratamiento, prestadores de servicios técnicos u otros
    terceros.
  + El *plazo de conservación* de mis datos personales o, si no fuera posible,
    los criterios utilizados para determinarlo.
  + Cuando mis datos personales no se hayan obtenido directamente de mí, toda la
    información disponible sobre su *origen o procedencia*.
  + La existencia de *decisiones automatizadas*, incluida la elaboración de
    perfiles, y, en su caso, de sistemas de validación, control, detección de
    fraude, prevención de abuso, medidas anti-bot o mecanismos equivalentes
    aplicados a mis datos, así como información significativa sobre la lógica
    aplicada, su importancia y las consecuencias previstas.
  + En su caso, información sobre las *garantías adecuadas* aplicables si hubiera
    transferencias internacionales de datos.

  #section-title([Datos de cita y trazabilidad])

  Asimismo, y con el fin de concretar adecuadamente el objeto de la solicitud y
  de acotar el ejercicio del derecho al tratamiento identificado, solicito
  específicamente que se me facilite copia o acceso a todos los *datos
  personales, metadatos, históricos y registros* asociados a la cita con
  justificante *#meta.appointment-code*, así como a cualesquiera otros registros
  del tratamiento *#meta.treatment-name* vinculados total o parcialmente a mis
  identificadores personales, datos de contacto, solicitudes de cita o citas en
  el sistema de cita previa de extranjería, incluyendo, en la medida en que
  constituyan datos personales relativos a mi persona y obren en poder del
  responsable:

  - referencias o identificadores de cita;
  - procedimiento, oficina, provincia o unidad vinculada a cada registro;
  - fechas y horas de alta, solicitud, reserva, confirmación, modificación,
    cancelación, comparecencia, no comparecencia o cualquier otro cambio de
    estado;
  - valores de mis datos identificativos y de contacto que consten en cada
    registro;
  - *historial de modificaciones* de mis datos identificativos o de contacto,
    incluyendo la fecha y hora de cada modificación y, en su caso, la categoría
    de usuario, unidad o sistema que la realizó;
  - anotaciones, incidencias, marcas, flags, observaciones o campos internos
    asociados a mis registros;
  - información sobre las *categorías de usuarios, unidades, perfiles internos,
    encargados o sistemas* que hayan accedido, tratado o modificado mis datos
    personales.

  #section-title([Información adicional])

  Solicito igualmente copia de la *cláusula informativa o aviso de privacidad*
  aplicable al tratamiento de mis datos en el momento o momentos en que fueron
  recogidos o utilizados en relación con el sistema de cita previa de extranjería.

  Solicito que la respuesta se remita en *formato electrónico* a la siguiente
  dirección: *#meta.email*.

  #v(1.6em)

  En *#meta.place*, a *#meta.date*.

  #v(2.2em)

  *Firmado:* \
  *#meta.full-name*
]