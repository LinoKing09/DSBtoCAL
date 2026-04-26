The module DSBapi returns a JSON list. By default the Array will look like this: 
| Key | Value | Notiz |
| --- | ---   | ---   |
| `type` | `Vertretung` | Art des Eintrags |
| `class` | `5D`  | Klasse |
| `lesson` | `12`  | Schulstunde |
| `room` | `R404`  | (Neuer) Raum |
| `new_subject` | `M-GK1`  | Neuer Kurs |
| `subject` | `IF-LK4`  | Ursprüngliches Fach / Kurs |
| `new_teacher` | `NEUM`  | Neuer Lehrer |
| `teacher` | `BIMM`  | Ursprünglicher Lehrer |
| `date` | `01.01.2019`  | Datum |
| `day` | `Montag`  | Wochentag |
| `updated` | `02.02.2019 12:13`  | Letztes Update |

Depending on different schools Keys and their corresponding values may vary heavily.

My school (#####) for example:
| Key | Actual Meaning | note |
| --- | ---   | ---   |
| `type` | Klasse | 
| `class` | Stunde  |
| `lesson` | Art  | 
| `room` | Fach  | 
| `new_subject` | Raum  | 
| `subject` | Vertreter  |
| `new_teacher` | (Lehrer)  |
| `teacher` | (Le.) nach |
| `date` | Datum | as default
| `day` | Wochentag | as default
| `updated` | Stand  | as efault