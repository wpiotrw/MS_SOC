---
title: Collect data from Cisco Secure Firewall devices with ASA or FTD connectors | Microsoft Learn
description: Learn when to use the Microsoft Sentinel connectors for Cisco Secure Firewall devices running ASA or FTD, with links to the appropriate installation steps.
canonicalUrl: https://learn.microsoft.com/en-us/azure/sentinel/cisco-ftd-firewall
platformId: 7122da49-17f3-f017-3d24-9ff908d6fec9
---

# Collect data from Cisco Secure Firewall devices with ASA or FTD connectors

Microsoft Sentinel provides two connectors that collect logs from Cisco Secure Firewall devices, depending on whether the devices run the Firewall Threat Defense (FTD) or Adaptive Security Appliance (ASA) software. This article explains when to use each connector and provides links to installation instructions.

## Collect Syslog from a Cisco FTD or ASA device

To collect syslog from FTD or ASA devices, use the [Cisco ASA/FTD via AMA connector](data-connectors-reference#cisco-asaftd-via-ama). For information on syslog configuration guidance for Cisco FTD, see the Cisco documentation [External Logging Configuration](https://secure.cisco.com/secure-firewall/docs/external-logging-configuration).

## Collect CEF logs from a Cisco FTD device

To collect CEF logs from a Cisco FTD device:

Warning

The eNcore client is no longer being updated, and Cisco recommends the syslog format for new deployments. Use the following steps only if you specifically need the CEF path.

1. Install and configure the eNcore eStreamer client, which collects logs from FTD devices (via the Firewall Management Center) and converts them to Common Event Format (CEF). For more information, see the full [Cisco eStreamer eNcore installation guide](https://www.cisco.com/c/en/us/td/docs/security/firepower/670/api/eStreamer_enCore/eStreamereNcoreSentinelOperationsGuide_409.html).
2. Install [CEF via AMA connector](connect-cef-syslog-ama).