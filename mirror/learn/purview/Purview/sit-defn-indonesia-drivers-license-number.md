---
title: Indonesia Drivers License Number entity definition | Microsoft Learn
description: Indonesia Drivers License Number sensitive information type entity definition.
canonicalUrl: https://learn.microsoft.com/en-us/purview/sit-defn-indonesia-drivers-license-number
platformId: 63319505-cbf0-cb51-6918-79f652625cac
---

# Indonesia Drivers License Number entity definition

## Format

Twelve or Fourteen digits

## Pattern

Twelve digits:

- any digit between 4-9
- followed by any digit between 0-9
- followed either 0 or 1
- followed by any nine digits between 0-9

Fourteen digits

- four digits
- followed by hyphen -
- four digits
- followed by hyphen -
- six digits

## Checksum

No

## Keyword Highlighting

Supported

When keyword highlighting is supported in the contextual summary for a sensitive information type or a trainable classifier, in the **Contextual Summary** view of activity explorer, the keywords in a document that were matched to a policy are highlighted.

## Definition

A DLP policy has medium confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regex `Regex_indonesia_drivers_license_number` finds content that matches the pattern.
- A keyword from `Keyword_indonesia_drivers_license_number` is found.

A DLP policy has low confidence that it's detected this type of sensitive information if, within a proximity of 300 characters:

- The regex `Regex_indonesia_drivers_license_number` finds content that matches the pattern.
- A keyword from `Keyword_indonesia_drivers_license_number` is found.

```xml
<!-- Indonesia Drivers License Number -->
    <Entity id="67d902ee-c3ce-44a2-81ac-e9746e7d60a1" patternsProximity="300" recommendedConfidence="75" relaxProximity="true">
      <Pattern confidenceLevel="75">
        <IdMatch idRef="Regex_indonesia_drivers_license_number" />
        <Match idRef="Keyword_indonesia_drivers_license_number" />
      </Pattern>
      <Pattern confidenceLevel="65">
        <IdMatch idRef="Regex_indonesia_drivers_license_number" />
      </Pattern>
    </Entity>
```

## Keywords

### Keyword\_indonesia\_drivers\_license\_number

- SIM
- Surat Ijin Mengemudi
- SMART SIM
- Non-SMART SIM
- nomor SIM
- nomor lisensi
- DriverLic
- DriverLics
- DriverLicense
- DriverLicenses
- Driver Lic
- Driver Lics
- Driver License
- Driver Licenses
- DriversLic
- DriversLics
- DriversLicense
- DriversLicenses
- Drivers Lic
- Drivers Lics
- Drivers License
- Drivers Licenses
- Driver'Lic
- Driver'Lics
- Driver'License
- Driver'Licenses
- Driver' Lic
- Driver' Lics
- Driver' License
- Driver' Licenses
- Driver'sLic
- Driver'sLics
- Driver'sLicense
- Driver'sLicenses
- Driver's Lic
- Driver's Lics
- Driver's License
- Driver's Licenses
- DriverLic#
- DriverLics#
- DriverLicense#
- DriverLicenses#
- Driver Lic#
- Driver Lics#
- Driver License#
- Driver Licenses#
- DriversLic#
- DriversLics#
- DriversLicense#
- DriversLicenses#
- Drivers Lic#
- Drivers Lics#
- Drivers License#
- Drivers Licenses#
- Driver'Lic#
- Driver'Lics#
- Driver'License#
- Driver'Licenses#
- Driver' Lic#
- Driver' Lics#
- Driver' License#
- Driver' Licenses#
- Driver'sLic#
- Driver'sLics#
- Driver'sLicense#
- Driver'sLicenses#
- Driver's Lic#
- Driver's Lics#
- Driver's License#
- Driver's Licenses#