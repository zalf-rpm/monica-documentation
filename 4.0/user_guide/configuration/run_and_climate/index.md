# Run and climate

## `run`: the simulation period

```
"run": {"start": "1991-01-01", "end": "1997-12-31"}
```

| Key     | Value                         | Default                           |
| ------- | ----------------------------- | --------------------------------- |
| `start` | the first day, `"YYYY-MM-DD"` | the first day of the climate data |
| `end`   | the last day                  | the last day of the climate data  |

Without `run`, MONICA simulates every day the climate data has. (In MONICA 3 the period was the `start-date` and `end-date` of `climate.csv-options`, or `monica-run`'s `-sd` and `-ed`, which MONICA 4 no longer has.)

The days from `start` to `end` must all be in the climate data; a missing day is an error that names it.

______________________________________________________________________

## `climate`: the weather

MONICA needs one value per day of

- `tmin`, `tmax` (°C) - `tavg` is calculated as their mean when it is missing,
- `precip` (mm),
- `globrad` (MJ m-2) - or `sunhours` (h), from which MONICA calculates the global radiation.

It also uses `relhumid`, `wind` and others when they are there (see the [list of elements](#climate-elements)).

```
"climate": {
  "files": "climate.csv",
  "csv": {
    "separator": ";",
    "header_lines": 2,
    "columns": {
      "date": {"from": "DE-date", "pattern": "DD.MM.YYYY"},
      "globrad": {"unit": "J/cm2"}
    }
  }
}
```

| Key                                                          | Value                                                                                                                                                                                                    |
| ------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `files`                                                      | one path or a list of paths to CSV files, relative to the document                                                                                                                                       |
| `csv`                                                        | how to read them: the [CSV options](#csv-options) and the [`columns`](#columns-which-column-is-which-element)                                                                                            |
| `annual_average_temperature`, `annual_temperature_amplitude` | the site's long-term annual mean air temperature and amplitude [°C], used by the soil temperature model; MONICA calculates them from the data when they are missing, which needs at least a year of data |
| `text`                                                       | the CSV file's content itself, as a text (instead of `files`)                                                                                                                                            |
| `data`                                                       | the data as MONICA's internal JSON (for programs, e.g. server requests)                                                                                                                                  |
| `capnp`                                                      | Cap'n Proto services to read the data from (see [below](#climate-data-from-a-service))                                                                                                                   |

______________________________________________________________________

## CSV options

| Key                                | Value                                                                                                                                         | Default                            |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------- |
| `separator`                        | the column separator: `","`, `";"`, `"\t"`, ...; every character given separates; `"whitespace"`: runs of blanks and tabs (fixed-width files) | `","`                              |
| `decimal_separator`                | `"."` or `","` (`1,5` - with another separator)                                                                                               | `"."`                              |
| `header_lines`                     | the number of header lines before the data (the column names, units, ...)                                                                     | `1`                                |
| `header_line`                      | the line (1-based) with the column names                                                                                                      | `1`                                |
| `units_line`                       | a line with each column's unit, e.g. `2`; used for every column whose unit isn't given in `columns`                                           | none                               |
| `data_start_line`, `data_end_line` | the first and last line (1-based) of the data                                                                                                 | after the header lines, to the end |
| `column_names`                     | the column names, for a file without a header line                                                                                            |                                    |
| `missing_values`                   | the fields that mean "no value", e.g. `["NA", "", -9999]`; a day without a required element is left out (and then reported as missing)        |                                    |

The names of MONICA 3 are still read (`csv-separator`, `no-of-climate-file-header-lines`, ...) with a warning.

______________________________________________________________________

## `columns`: which column is which element

`columns` is keyed by **MONICA's climate element** and says where it comes from. A column of the file that already has an element's name (`tmin`, `precip`, `globrad`, ...) needs no entry.

| Entry                                                  | Meaning                                                               |
| ------------------------------------------------------ | --------------------------------------------------------------------- |
| `"tmax": "Tx"`                                         | the element `tmax` is the file's column `Tx`                          |
| `"globrad": {"from": "Rs", "unit": "J/cm2"}`           | the column `Rs`, in J cm-2, converted into MJ m-2                     |
| `"globrad": {"unit": "J/cm2"}`                         | the column of the same name (`globrad`), converted                    |
| `"precip": {"calc": [["*", 1.1]]}`                     | the column `precip`, changed by a calculation                         |
| `"date": {"from": "DE-date", "pattern": "DD.MM.YYYY"}` | the date, in this pattern                                             |
| `"co2": {"value": 400}`                                | a new column, not in the file: a constant                             |
| `"tavg": {"calc": ["tmin", ["+", "tmax"], ["/", 2]]}`  | a new column, calculated from others (here for a file without `tavg`) |

This is the other way round than MONICA 3's `header-to-acd-names`, which was keyed by the file's column names.

### Dates

The date can be given

- as one column: `"iso-date": "Date"` (`2001-12-31`), `"de-date": "Datum"` (`31.12.2001`), or any pattern: `"date": {"from": "Date", "pattern": "DD/MM/YYYY"}` (`DD`, `MM`, `YYYY` and the separators of the file);
- as columns `day`, `month`, `year`, or `doy` (day of the year) and `year`.

A file whose date column is called `iso-date` or `de-date` needs no entry.

### Units

A `unit` converts the column into MONICA's unit. Without one, a column is taken to be in MONICA's unit already - unless `units_line` names a line with the units, then the unit of that line is used.

| Quantity      | Units MONICA converts                                                                            |
| ------------- | ------------------------------------------------------------------------------------------------ |
| temperature   | `°C`, `K`, `°F`                                                                                  |
| radiation     | `MJ/m2`, `kJ/m2`, `J/m2`, `J/cm2`, `Wh/m2`, `kWh/m2`, `W/m2` (a daily mean), `cal/cm2` (langley) |
| water         | `mm`, `cm`, `m`, `in`, `kg/m2`                                                                   |
| wind speed    | `m/s`, `km/h`, `kn`, `mph`                                                                       |
| duration      | `h`, `min`, `s`                                                                                  |
| shares        | `%`, `fraction` (0-1), `okta`                                                                    |
| pressure      | `Pa`, `hPa`/`mbar`, `kPa`, `bar`, `mmHg`                                                         |
| concentration | `ppm`, `ppb`                                                                                     |

The spelling is free in blanks and `_`, `J cm-2` is `J/cm2`, and a trailing per day may be given (`MJ m-2 d-1`).

### Calculations: `calc`

`calc` is a list of steps applied from left to right, without operator precedence. A step is `[operator, operand]` or, for a function, `[operator]`:

|           |                                                                                                                                                        |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| operators | `+` `-` `*` `/` `^` `%` `min` `max` `<` `<=` `>` `>=` `==` `!=`                                                                                        |
| functions | `neg` `abs` `sqrt` `exp` `ln` `log10` `floor` `ceil`                                                                                                   |
| operands  | a number; another element of `columns` (its column, in MONICA's unit); a column of the file by its name; `{"column": "x", "calc": [...]}` for brackets |

A `calc` that starts with steps changes the column it belongs to: `"precip": {"calc": [["*", 1.1]]}` is 10 % more rain. A `calc` that starts with a value (an element, a column or a number) makes a new column: `"x2": {"calc": ["tmax", ["-", "tmin"]]}` is the daily temperature range.

The order is: the file's number, its `unit`, then `calc` - a `calc` works in MONICA's units.

A climate scenario from the measured weather

The measured weather 2 °C warmer, with 10 % more rain and 550 ppm CO2, calculated while the file is read - no second climate file:

```
"climate": {
  "files": ["climate.csv"],
  "csv": {
    "separator": ";",
    "header_lines": 2,
    "units_line": 2,
    "columns": {
      "date": {"from": "DE-date", "pattern": "DD.MM.YYYY"},
      "tmin": {"calc": [["+", 2]]},
      "tmax": {"calc": [["+", 2]]},
      "tavg": {"calc": [["+", 2]]},
      "precip": {"calc": [["*", 1.1]]},
      "co2": {"value": 550}
    }
  }
}
```

The release packages contain it as `projects/Hohenfinow2-format2-features/climate-scenario.jsonc`.

One column of the file may feed several elements (`"tmax": "Tx", "x1": "Tx"`); only the first of them can have its own `unit` or `pattern`.

### Climate elements

| Element                                                              | Unit   |                                                                                                                                                                                     |
| -------------------------------------------------------------------- | ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `tmin`, `tavg`, `tmax`                                               | °C     | minimum, mean, maximum air temperature; required: `tmin`, `tmax`                                                                                                                    |
| `precip`                                                             | mm     | precipitation; required                                                                                                                                                             |
| `globrad`                                                            | MJ m-2 | global radiation; required, or `sunhours`                                                                                                                                           |
| `sunhours`                                                           | h      | sunshine duration                                                                                                                                                                   |
| `relhumid`                                                           | %      | relative humidity                                                                                                                                                                   |
| `wind`                                                               | m s-1  | wind speed (at the height `wind_speed_height` of the [environment parameters](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/parameters/index.md)) |
| `cloudamount`                                                        | %      | cloud cover                                                                                                                                                                         |
| `airpress`                                                           | hPa    | air pressure                                                                                                                                                                        |
| `vaporpress`                                                         | kPa    | vapour pressure                                                                                                                                                                     |
| `co2`                                                                | ppm    | atmospheric CO2 concentration (instead of the environment parameters')                                                                                                              |
| `o3`                                                                 | ppb    | atmospheric O3 concentration                                                                                                                                                        |
| `et0`                                                                | mm     | reference evapotranspiration, if given instead of calculated                                                                                                                        |
| `daylength`                                                          | h      | day length                                                                                                                                                                          |
| `iso-date`, `de-date`, `pattern-date`, `day`, `month`, `year`, `doy` |        | the date                                                                                                                                                                            |
| `x1` ... `x10`                                                       |        | any values, for outputs                                                                                                                                                             |
| `skip`                                                               |        | a column to ignore                                                                                                                                                                  |

______________________________________________________________________

## Several climate files

`files` may be a list. The first file is read as the base, the others are merged into it **by climate element**:

- Where the periods overlap, a later file's elements replace the earlier ones' - also if the later file has only some elements. A file with just a `co2` column, or with other temperatures for some years, works.
- An element that only a later file has is added if that file covers the whole period.
- The period is extended (a later file starts earlier or ends later) only by a file that has all the elements.

```
"climate": {
  "files": ["climate.csv", "co2-scenario.csv"],
  "csv": {"separator": ";", "header_lines": 2}
}
```

All files are read with the same `csv` options, so they need the same layout: the same separator, header lines and date column. Here `co2-scenario.csv` could be

```
DE-date;co2
;ppm
01.01.1991;500
02.01.1991;500
...
```

(with `"date": {"from": "DE-date", "pattern": "DD.MM.YYYY"}` in `columns`). A later file only needs the required elements (`tmin`, `tmax`, `precip`, `globrad`) if it extends the period.

______________________________________________________________________

## Climate data from a service

A server request (and `monica-run`) can name Cap'n Proto climate services instead of files:

```
"climate": {"capnp": "capnp://<vat id>@host:port/<token>"}   // or a list of them
```

MONICA connects to the service and reads its time series. When `files` are given too, the service's data is merged in and wins on the days both have. A service that can't be reached is an error. See [MONICA servers](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/advanced/monica_server/index.md).

______________________________________________________________________

## Messages

Errors name the file, the line, the column and the value that can't be read; the required elements without a column (with how each column was mapped); the elements MONICA doesn't know; and the first missing day. Warnings point at implausible values, e.g.

```
Climate data warning: tmin > tmax on 2 day(s), the first on 1991-10-28 - check the column mapping and units.
```

Other warnings: negative `precip`, `globrad` outside 0-50 MJ m-2, `relhumid` outside 0-100 %.
