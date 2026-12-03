# Política de privacidad de CuentaObra

En vigor desde el 3 de diciembre de 2026. Versión anterior: 2 de diciembre de 2026.

Esta política explica qué hace la aplicación CuentaObra con tus datos, en iPhone, iPad y Android. Según el idioma, la aplicación puede llevar otro nombre: MaConstruction (francés), Costitecture (inglés), CuentaObra (español), Obraçamento (portugués), Ziegeld (alemán), ContoCantiere (italiano), Stenen & Centen (neerlandés). Esta política es válida para todas sus versiones.

## En resumen

- **No hay que crear ninguna cuenta. Sin publicidad. Sin rastreadores publicitarios.** No vendemos ningún dato.
- **Tus obras se quedan contigo**: en tu teléfono y en tu propia copia de seguridad de iCloud o Google. No tenemos acceso a ellas.
- **Compartir en pareja**: una copia cifrada de extremo a extremo pasa por nuestro servidor. Ni nosotros ni el proveedor de alojamiento podemos leerla.
- **Estadísticas anónimas desactivadas por defecto.** La aplicación te hace una sola pregunta. Solo se envían si respondes «Compartir».
- **Lectura de facturas en el teléfono**: no se envía ninguna imagen a un servicio externo para leerla.
- **Sin publicidad, sin rastreo.**
- **Compras gestionadas por Apple o Google.** No vemos ni tu nombre ni tu medio de pago.

## 1. Quién es responsable de tus datos

**Responsable del tratamiento**
- Yamin Alouache, empresario individual.
- Dirección: 9B rue Antoine Durafour, 42420 Lorette, France.
- Correo electrónico: discount421@outlook.fr.

**Responsable de la protección de la información personal** (Quebec y Canadá)
- Esta función se designa por su título: «Responsable de la protección de la información personal».
- Contacto: discount421@outlook.fr o 9B rue Antoine Durafour, 42420 Lorette, France.

**Representantes**
- Unión Europea: el editor está establecido en Francia. No se necesita ningún representante.
- Suiza: no se ha designado ningún representante. La ley suiza no lo exige en nuestro caso.
- Reino Unido: la versión 2.0 no se ofrece allí por el momento. La cuestión del representante se resolverá antes de cualquier lanzamiento en el Reino Unido.
- Australia y Nueva Zelanda: no se exige ningún representante.
- Emiratos Árabes Unidos y Catar: no se ha designado ningún representante.

## 2. Nuestros principios

- Recogemos los menos datos posibles.
- Nunca leemos el contenido de tus obras.
- Sin cuenta. La aplicación no crea ningún identificador de teléfono ni de usuario y no usa identificador publicitario. En Android, los diagnósticos de las bibliotecas de Google tienen su propio identificador, descrito en el § 3.5.
- Sin publicidad, sin perfiles, sin reventa, sin seguimiento de una aplicación a otra.
- No se toma ninguna decisión automatizada sobre ti.

## 3. Qué hace la aplicación, tratamiento por tratamiento

### 3.1 Lo que introduces se queda en tu teléfono

**Datos afectados.** Obras, partidas, presupuesto, gastos, abonos, plazos de pago, presupuestos de profesionales, facturas, fotos, documentos, profesionales y sus datos de contacto, lista de compras (artículos, precios anotados, referencias, enlaces, gastos de envío), país y moneda de la obra.

- Todo se guarda en la aplicación, en tu dispositivo.
- No recibimos nada de todo ello.
- Los datos se conservan mientras no los elimines: elimina una obra o desinstala la aplicación.

Si introduces los datos de contacto de un profesional, también se quedan en tu teléfono. Nunca se nos envían.

### 3.2 Copia de seguridad en tu iCloud o en tu cuenta de Google

**iPhone y iPad.** Si iCloud está activado, tus datos, facturas y presupuestos incluidos, se sincronizan en tu iCloud privado, en Apple. Solo tu cuenta de Apple tiene acceso a ellos.

**Android.**
- La copia de seguridad del teléfono (Google) puede conservar la base de datos y los ajustes de la aplicación, sin los archivos adjuntos (fotos y archivos de facturas y presupuestos). Solo se hace si el teléfono cifra sus copias de seguridad, es decir, si tiene un código de bloqueo.
- Si la activas, la copia de seguridad automática escribe una copia completa (un archivo ZIP, adjuntos incluidos), como máximo una vez al día, en tu Google Drive o en la ubicación que elijas. Solo tu cuenta tiene acceso a ella.

**Copia de seguridad manual (gratuita).** Un solo archivo lo contiene todo. Se guarda donde tú elijas.

**¿Quién es responsable?** Estas copias de seguridad se hacen en tu propia cuenta, según tus ajustes. Apple y Google las gestionan según sus propias políticas. No tenemos acceso a ellas.

**Duración.** Mientras las conserves. Puedes eliminarlas desde los ajustes de tu cuenta de Apple o de Google.

### 3.3 Compartir en pareja (CuentaObra Plus)

**Para qué sirve.** Seguir una obra entre dos personas, en iPhone y Android, sin cuenta. Invitar requiere CuentaObra Plus; unirse es gratis.

**Cómo protege tus datos.**
- La invitación crea en tu teléfono una clave secreta, generada al azar (256 bits).
- Esta clave solo viaja en el código QR o en el enlace que muestras a tu pareja. Se coloca después del signo «#», que los navegadores nunca envían a un servidor.
- Cualquier persona que tenga este código QR o este enlace puede unirse a la obra. Muéstralo solo a la persona elegida.
- La obra y sus archivos se cifran en el teléfono antes del envío (AES-256-GCM, con claves derivadas mediante HKDF-SHA256). Ni nosotros ni el proveedor de alojamiento podemos leerlos.
- La sincronización se hace cuando la aplicación está abierta.

**Lo que pasa por el servidor.**
- El estado cifrado de la obra, depositado por cada teléfono.
- Las facturas, presupuestos y fotos cifrados que pide el otro teléfono.
- La huella (hash) del token de acceso al uso compartido. El servidor nunca guarda el token en sí, ni la clave.

**Lo que ve el servidor.**
- Un número de uso compartido y un número de dispositivo, generados al azar.
- El identificador de los documentos intercambiados, el tamaño de los datos y las fechas de intercambio.
- La dirección IP, en los registros técnicos del proveedor de alojamiento.

No ve ningún nombre, ningún importe, ningún proveedor ni ninguna factura legible.

**Base jurídica.** La ejecución del servicio que solicitas (artículo 6.1.b del RGPD).

**Plazos de conservación.**

| Dato | Duración |
|---|---|
| Archivo cifrado (factura, presupuesto, foto) | se borra en cuanto el otro teléfono lo ha recibido y, como máximo, a los 30 días |
| Estado cifrado de la obra | mientras se use el uso compartido; se borra como máximo tras 13 meses sin ninguna visita |
| Dirección IP en los registros del proveedor de alojamiento | 1 día |

**Dejar de compartir.** Más › «Dejar de compartir en este teléfono» borra del servidor la copia de este teléfono. Cuando ya no participa ningún teléfono, el uso compartido desaparece. Tu obra se queda en tu teléfono.

### 3.4 Estadísticas de uso anónimas

**Desactivadas por defecto.** Al principio, la aplicación hace una sola pregunta, «Estadísticas anónimas», con dos respuestas de igual importancia: «Compartir» y «No compartir».
- Para un usuario nuevo, la pregunta aparece después de crear su primera obra.
- Mientras no hayas respondido «Compartir», no se cuenta ni se envía nada.
- Si ya usabas una versión anterior, la pregunta aparece la primera vez que abres la versión 2.0. No se envía nada antes de tu respuesta. Si ya habías desactivado las estadísticas, siguen desactivadas y la pregunta no se repite.
- Puedes cambiar de opinión en cualquier momento, de forma gratuita: Más › Privacidad › Estadísticas anónimas.

**Para qué sirven.** Saber cuántas personas usan la aplicación, con qué frecuencia y qué funciones se usan más, para mejorarla. Nada más.

**Lo que se envía** al servidor de Supabase (Fráncfort), si has respondido «Compartir», en forma de un pequeño resumen en cada uso:
- el tipo de teléfono (iPhone o Android), la versión de la aplicación y la región configurada en el teléfono (por ejemplo, «ES»), nunca tu ubicación;
- el día; si se trata de la primera apertura o del primer uso del día;
- el número de días desde el uso anterior y desde la instalación (contados sobre 13 meses como máximo);
- el tiempo pasado en la aplicación;
- la modalidad utilizada: gratuita, Plus mensual, Plus anual o Plus de por vida;
- contadores de una lista cerrada, por ejemplo «obra creada», «gasto añadido», «abono añadido», «artículo de la lista de compras añadido», «precio anotado añadido», «presupuesto de comparación elegido», «informe PDF», «uso compartido activado», «oferta Plus consultada», «compra Plus».

**Lo que nunca se envía.** Ningún importe ni presupuesto. Ninguna factura, ningún presupuesto de profesional, ninguna foto. Ningún nombre de obra, de partida, de profesional, de artículo ni de proveedor. Ninguna referencia, ningún enlace, ninguna dirección, ningún dato de contacto. Ningún texto introducido. Ningún identificador de teléfono ni de usuario.

Cada resumen lleva solo un número generado al azar únicamente para él. Este número sirve para no contar dos veces el mismo resumen si se corta la conexión.

**Lo que se conserva.** Al recibirlo, el resumen se suma a unos totales por día (por ejemplo, «12 informes PDF el 3 de marzo en iPhone») y después se descarta. No se guarda ninguna línea por teléfono ni por persona.

**Base jurídica.** Tu consentimiento (artículo 6.1.a del RGPD y normas sobre el acceso a la información del teléfono). Puedes retirarlo en cualquier momento. La retirada no afecta a los envíos ya realizados.

**Plazos de conservación.**

| Dato | Dónde | Duración |
|---|---|---|
| Resúmenes pendientes de envío (sin conexión) | en el teléfono | 30 días como máximo, 100 resúmenes como máximo |
| Fecha de instalación y fecha del último uso | en el teléfono | 13 meses como máximo |
| Resumen recibido | servidor | se suma de inmediato a los totales y después se descarta |
| Números antiduplicados | servidor | 40 días |
| Totales por día | servidor | 25 meses |
| Dirección IP en los registros del proveedor de alojamiento | servidor | 1 día |

Si desactivas las estadísticas, se borra todo lo que les servía en el teléfono.

### 3.5 Cámara y lectura de facturas

- La cámara solo sirve, cuando tú lo pides, para fotografiar o escanear tus facturas y presupuestos, y para leer el código QR de invitación de tu pareja.
- La lectura automática (importe, fecha, proveedor) se hace en el teléfono. No se envía ninguna imagen a un servicio externo para leerla.
- **En iPhone y iPad**, la lectura usa las funciones integradas de Apple (Vision, PDFKit). No se envía nada.
- **En Android**, el reconocimiento de texto de ML Kit está integrado en la aplicación. El escáner de documentos y el lector de códigos QR proceden de los servicios de Google Play. Estas bibliotecas de Google envían a Google, de forma cifrada, información técnica de diagnóstico: modelo y versión del teléfono, versión de la aplicación, rendimiento (tiempo de procesamiento), códigos de error y un identificador propio de cada instalación. No envían ni tus facturas, ni los textos leídos, ni tus datos de contacto. Google trata esta información según sus propias normas.

### 3.6 Recordatorios

Los recordatorios de pago y de entrega (CuentaObra Plus) son notificaciones programadas en tu teléfono. No pasan por ningún servidor. El teléfono te pide primero permiso para mostrar notificaciones.

### 3.7 Enlaces de la lista de compras

- Un enlace guardado en la lista de compras se abre en tu navegador, solo cuando lo tocas.
- El sitio web visitado ve tu visita como cualquier otra. Se aplica su propia política de privacidad.
- No recibimos nada. La aplicación no añade ningún código de seguimiento al enlace.

### 3.8 Compras de CuentaObra Plus

- Las compras las procesa el App Store (Apple) o Google Play, según sus propias condiciones. Actúan como responsables de esos datos.
- La aplicación comprueba en el teléfono, con la tienda, si Plus está activo.
- No recibimos ni tu nombre, ni tus datos de contacto, ni tu medio de pago. Solo vemos los totales de ventas que nos facilitan Apple y Google.

### 3.9 Página de invitación y sitio web

- La página de invitación y el sitio web de la aplicación no contienen cookies, ni estadísticas, ni scripts externos. La página de invitación no envía nada: la clave se queda después del «#».
- Como en cualquier sitio web, el proveedor de alojamiento del sitio ve la dirección IP de los visitantes en sus registros técnicos.
- Proveedor de alojamiento del sitio: GitHub Pages, servicio de GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, Estados Unidos.

### 3.10 Cuando nos escribes

- **Datos.** Tu dirección de correo electrónico, tu mensaje y lo que decidas adjuntar.
- **Finalidad.** Responderte.
- **Base jurídica.** Nuestro interés legítimo en responder a las preguntas (artículo 6.1.f del RGPD), o la ejecución del contrato si nos escribes sobre tu compra.
- **Duración.** Como máximo 2 años y 3 meses después del último intercambio. Hacemos esta revisión nosotros mismos una vez por trimestre: las conversaciones cuyo último mensaje tiene más de 2 años se suprimen entonces, también de la carpeta de elementos eliminados. No hay supresión automática.
- **Proveedor de correo electrónico.** Microsoft (servicio Outlook.com), que recibe los correos enviados a la dirección de asistencia.

Consejo: no envíes facturas ni datos personales que no sean útiles para tu pregunta.

### 3.11 Estadísticas de las tiendas

Apple y Google pueden facilitar al desarrollador cifras globales y anónimas: número de descargas, países, informes de fallos. Depende de los ajustes de uso compartido de tu teléfono. Puedes modificarlos en los ajustes de privacidad de tu teléfono.

### 3.12 Solicitud de valoración

La aplicación puede proponerte que la valores, mediante el sistema oficial de la App Store (Apple) o de Google Play. Tu valoración y tu reseña las gestiona la tienda, según sus propias normas. La aplicación no las recibe.

## 4. Tabla resumen

| Tratamiento | Datos | Base jurídica | Duración | Quién tiene acceso |
|---|---|---|---|---|
| Uso de la aplicación | lo que introduces | — (se queda en tu teléfono) | hasta su eliminación | solo tú |
| Copia de seguridad de iCloud o Google | copia de tus datos | — (tu propia cuenta) | según tus ajustes | tu cuenta de Apple o de Google |
| Compartir en pareja | datos cifrados, números generados al azar, dirección IP | contrato (6.1.b) | ver § 3.3 | tu pareja; Supabase (sin poder leerlos) |
| Estadísticas anónimas | resumen de uso, dirección IP | consentimiento (6.1.a) | ver § 3.4 | el editor; Supabase |
| Diagnósticos de ML Kit (Android) | información técnica | interés legítimo (6.1.f) | según Google | Google |
| Compras de Plus | datos de compra | contrato, con Apple o Google | según Apple o Google | Apple o Google |
| Mensajes a la asistencia | correo electrónico, mensaje | interés legítimo (6.1.f) | como máximo 2 años y 3 meses después del último intercambio (revisión manual cada trimestre) | el editor; proveedor de correo electrónico |

## 5. Proveedores y destinatarios

| Proveedor | Función | Ubicación |
|---|---|---|
| Supabase Pte. Ltd (Singapur) | encargado del tratamiento: alojamiento del servidor de uso compartido y de las estadísticas | Unión Europea (Fráncfort, Alemania) |
| Apple | tienda, pagos, iCloud; responsable de sus propios tratamientos | según Apple |
| Google | tienda, pagos, copia de seguridad de Google, ML Kit; responsable de sus propios tratamientos | según Google |
| GitHub, Inc. (GitHub Pages) | alojamiento del sitio web y de la página de invitación | Estados Unidos |
| Microsoft (Outlook.com) | recepción de los correos electrónicos de asistencia | según Microsoft |

- Supabase recurre a sus propios proveedores técnicos, por ejemplo para la infraestructura y la protección de la red. Están regulados por el contrato de tratamiento de datos de Supabase.
- No transmitimos tus datos a nadie más, salvo que la ley nos obligue a ello.

## 6. Datos tratados fuera de tu país

- Los datos del servidor se almacenan en la Unión Europea.
- Supabase Pte. Ltd es una empresa establecida en Singapur, fuera de la Unión Europea. Sigue siendo posible un acceso desde fuera de la Unión Europea, por ejemplo para el soporte técnico. Está regulado por las cláusulas contractuales tipo de la Comisión Europea, previstas en el contrato de Supabase.
- Para el Reino Unido y Suiza, estas cláusulas se aplican con los complementos previstos por su legislación.
- El sitio web está alojado en Estados Unidos por GitHub (§ 3.9). Los correos de asistencia los recibe Microsoft (§ 3.10).
- **Canadá y Quebec**: tu información puede tratarse fuera de Canadá y fuera de Quebec, en particular en la Unión Europea y en los Estados Unidos. Sigue protegida por las medidas descritas aquí.
- **Australia y Nueva Zelanda**: tu información puede tratarse fuera de tu país, en particular en la Unión Europea y en los Estados Unidos. Sigue protegida por las medidas descritas aquí.
- **Emiratos Árabes Unidos y Catar**: tus datos personales pueden tratarse fuera de tu país, en particular en la Unión Europea y en los Estados Unidos. Siguen protegidos por las medidas descritas aquí.

## 7. Seguridad

- Todas las conexiones están cifradas (HTTPS).
- Compartir en pareja está cifrado de extremo a extremo (clave de 256 bits, AES-256-GCM, claves derivadas mediante HKDF-SHA256). La clave nunca se envía al servidor, que solo guarda la huella del token de acceso.
- En el teléfono, la clave de uso compartido se guarda en el llavero del iPhone o está protegida por el Keystore de Android. Está excluida de las copias de seguridad de Android.
- El servidor no expone sus tablas. Solo se permiten unas pocas operaciones controladas.
- Las estadísticas no contienen ningún identificador.
- No se realiza ningún envío desde las versiones de demostración y de prueba.

## 8. Tus derechos

### En todos los países

Puedes en cualquier momento:
- eliminar una obra en la aplicación, o desinstalar la aplicación;
- eliminar tus copias de seguridad desde tu cuenta de Apple o de Google;
- dejar de compartir en pareja: la copia cifrada de este teléfono se borra del servidor;
- desactivar las estadísticas anónimas: Más › Privacidad;
- escribirnos a discount421@outlook.fr para cualquier pregunta o solicitud.

**Un límite, con total sinceridad.** No tenemos cuentas, ni identificadores, ni ninguna forma de vincular las estadísticas o un uso compartido a una persona. Por tanto, no podemos encontrar «tus» estadísticas para mostrártelas o borrarlas (artículo 11 del RGPD). Para el uso compartido, la herramienta más segura es «Dejar de compartir» en la aplicación.

**Cómo ejercer tus derechos.**
- Escribe a discount421@outlook.fr o a 9B rue Antoine Durafour, 42420 Lorette, France.
- Es gratuito.
- Respondemos en el plazo de un mes, de 30 días en Quebec, en Canadá y en Australia, o de 20 días hábiles en Nueva Zelanda. Este plazo puede ampliarse en los casos previstos por la ley; te lo diremos.
- Podemos pedirte información para verificar tu identidad, solo si es necesario.

### Unión Europea y Espacio Económico Europeo (RGPD)

Tienes derecho de acceso, rectificación, supresión, limitación, oposición y portabilidad. Puedes retirar tu consentimiento en cualquier momento.

Puedes presentar una reclamación ante la autoridad de protección de datos de tu país:

| País | Autoridad | Sitio web |
|---|---|---|
| Francia | CNIL | cnil.fr |
| Bélgica | Autorité de protection des données | autoriteprotectiondonnees.be |
| Luxemburgo | CNPD | cnpd.public.lu |
| España | AEPD | aepd.es |
| Portugal | CNPD | cnpd.pt |
| Alemania | autoridad de protección de datos de tu Land | bfdi.bund.de (lista de autoridades) |
| Austria | Datenschutzbehörde | dsb.gv.at |
| Italia | Garante per la protezione dei dati personali | garanteprivacy.it |
| Países Bajos | Autoriteit Persoonsgegevens | autoriteitpersoonsgegevens.nl |
| Irlanda | Data Protection Commission | dataprotection.ie |

Como el editor está establecido en Francia, la CNIL es su autoridad principal.

### Suiza (nLPD)

Tienes derecho de acceso, rectificación, supresión y oposición, así como derecho a recibir tus datos. Autoridad: Préposé fédéral à la protection des données et à la transparence (PFPDT), edoeb.admin.ch.

### Reino Unido (UK GDPR)

Tienes los mismos derechos que en la Unión Europea. Autoridad: Information Commissioner's Office (ICO), ico.org.uk.

### Quebec (Ley 25)

- Tienes derecho de acceso, rectificación y retirada del consentimiento. También puedes pedir recibir tu información en un formato tecnológico estructurado y de uso común.
- Para cualquier solicitud o reclamación: el Responsable de la protección de la información personal, en discount421@outlook.fr.
- También puedes dirigirte a la Commission d'accès à l'information du Québec (CAI), cai.gouv.qc.ca.
- Privacidad por defecto: las estadísticas están desactivadas mientras no las hayas aceptado.

### Resto de Canadá (LPRPDE)

Tienes derecho de acceso y rectificación, y puedes retirar tu consentimiento. Autoridad: Commissariat à la protection de la vie privée du Canada, priv.gc.ca.

### Australia (Privacy Act 1988)

Puedes pedir el acceso a tu información personal y su corrección, y retirar tu consentimiento. Autoridad: Office of the Australian Information Commissioner (OAIC), oaic.gov.au.

### Nueva Zelanda (Privacy Act 2020)

Puedes pedir el acceso a tu información personal y su corrección, y retirar tu consentimiento. Autoridad: Office of the Privacy Commissioner, privacy.org.nz.

### Emiratos Árabes Unidos (Decreto-ley federal n.º 45 de 2021)

Puedes pedir el acceso a tus datos personales, su corrección o su supresión, y retirar tu consentimiento. Autoridad: UAE Data Office.

### Catar (Ley n.º 13 de 2016)

Puedes pedir el acceso a tus datos personales, su corrección o su supresión, y retirar tu consentimiento. Autoridad: National Cyber Security Agency (NCSA), ncsa.gov.qa.

### California y otros estados de los Estados Unidos

- **Categorías recogidas**: las descritas en el § 3 (estadísticas anónimas si las aceptas, datos técnicos de conexión, datos de uso compartido cifrados, correos electrónicos de asistencia).
- **Terceros** que pueden recibirlas: los proveedores del § 5.
- **Consultar o corregir tu información**: no hay cuenta. Los datos de tu obra se pueden modificar directamente en la aplicación. Para lo demás, escribe a discount421@outlook.fr.
- **Señales «Do Not Track»**: la aplicación y el sitio web no siguen a los usuarios a lo largo del tiempo ni de un sitio web o una aplicación a otra. Por tanto, funcionan igual tanto si tu navegador o tu dispositivo envía una señal «Do Not Track» como si no.
- **Seguimiento por terceros**: no se permite a ningún tercero recoger, a través de la aplicación o del sitio web, información sobre tu actividad en línea a lo largo del tiempo o en otros servicios.
- **Venta y uso compartido**: no vendemos tu información y no la compartimos con fines de publicidad personalizada.
- **Cambios**: te informamos de los cambios de esta política tal y como se indica en el § 10.
- Autoridad: Fiscal General de California (oag.ca.gov).

## 9. Menores

La aplicación está dirigida a adultos que gestionan una obra. No está pensada para menores. No recogemos a sabiendas ningún dato sobre ellos.

## 10. Modificaciones de esta política

- Podemos modificar esta política, por ejemplo cuando la aplicación cambia.
- La fecha de entrada en vigor se indica en la parte superior de la página.
- Si se trata de un cambio importante, te avisamos en la aplicación antes de que se aplique.
- Si un nuevo tratamiento requiere tu consentimiento, te lo pediremos antes.

## 11. Contacto

- Responsable del tratamiento: el editor indicado en el punto 1.
- Preguntas sobre tus datos: discount421@outlook.fr.
- Responsable de la protección de la información personal: discount421@outlook.fr.
