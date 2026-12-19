# OTCC-1:2022 inferred mapping

**Inferred** by this project, not published by the NCA. A starting point for analysis, not evidence of compliance. Topics are paraphrases, not NCA text.


## 1-1 Cybersecurity Policies and Procedures

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 1-1-1 | Document, approve and implement OT/ICS-specific cybersecurity policies and procedures | 1,2,3 | - | PM-1, PL-1 | GV.PO | high |
| 1-1-2 | Base OT/ICS policies on vendor recommendations and secure configuration guidance | 1,2,3 | SR 7.6 | CM-6, SA-5 | GV.PO | medium |
| 1-1-3 | Review OT/ICS policies periodically and after risk or organizational changes | 1,2,3 | - | PM-1 | GV.PO | high |

## 1-2 Cybersecurity Roles and Responsibilities

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 1-2-1 | Define and assign OT/ICS cybersecurity roles and responsibilities | 1,2,3 | - | PM-2, PS-9 | GV.RR | high |
| 1-2-1-1 | Approved RACI matrix for OT/ICS cybersecurity without conflicts of interest | 1,2,3 | - | AC-5, PM-2 | GV.RR | medium |
| 1-2-1-2 | Cybersecurity function holds the cybersecurity roles for OT/ICS assets | 1,2 | - | PM-2 | GV.RR | medium |

## 1-3 Cybersecurity Risk Management

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 1-3-1 | Establish an OT/ICS cybersecurity risk management methodology and assessments | 1,2,3 | - | RA-1, PM-9, RA-3 | GV.RM, ID.RA | high |
| 1-3-1-1 | Integrate OT/ICS cyber risk management with process safety risk management | 1,2,3 | - | PM-9, RA-3 | GV.RM | medium |
| 1-3-1-2 | Run risk assessments periodically, including third-party and regulatory changes | 1,2,3 | - | RA-3, SR-6 | ID.RA, GV.SC | medium |
| 1-3-1-3 | Record OT/ICS cyber risks in the organizational risk register | 1,2,3 | - | RA-3, PM-9 | GV.RM | medium |
| 1-3-1-4 | Assign each OT/ICS facility a level using the approved method | 1,2,3 | - | RA-2 | ID.AM, GV.RM | medium |
| 1-3-1-5 | Include qualitative cyber risk analysis in Process Hazard Analysis (PHA) | 1 | - | RA-3 | ID.RA | medium |
| 1-3-1-6 | Document and approve justification for requirements that cannot be implemented | 1,2,3 | - | RA-7, CA-5 | GV.RM | medium |
| 1-3-1-7 | Define, approve and reassess compensating controls for accepted risks | 1,2,3 | - | RA-7 | GV.RM | medium |

## 1-4 Cybersecurity in Industrial Control System Project Management

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 1-4-1 | Embed cybersecurity requirements in OT/ICS project management | 1,2,3 | - | SA-3, SA-8 | PR.PS | medium |
| 1-4-1-1 | Cover cybersecurity across the whole project lifecycle | 1,2,3 | - | SA-3, SA-4 | PR.PS | medium |
| 1-4-1-2 | Include cybersecurity checks in acceptance and integration testing (FAT/SAT) | 1,2 | SR 3.3 | SA-11, CA-2 | ID.IM | medium |
| 1-4-1-3 | Apply secure-by-design principles to OT/ICS architecture | 1,2,3 | SR 5.1 | SA-8, SA-17 | PR.IR | medium |
| 1-4-1-4 | Protect development and test environments | 1,2 | - | SA-3, CM-4 | PR.PS | medium |
| 1-4-2 | Review project cybersecurity requirements and their effectiveness periodically | 1,2 | - | SA-1 | GV.OV | medium |

## 1-5 Cybersecurity in Change Management

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 1-5-1 | Define, document and approve cybersecurity requirements for OT/ICS change management | 1,2,3 | - | CM-1, CM-3 | PR.PS | high |
| 1-5-2 | Implement change management cybersecurity requirements | 1,2,3 | - | CM-3 | PR.PS | high |
| 1-5-3 | Change management cybersecurity requirements to include the following | 1,2,3 | - | CM-3 | PR.PS | high |
| 1-5-3-1 | Cover cybersecurity throughout the change lifecycle | 1,2,3 | - | CM-3, CM-4 | PR.PS | high |
| 1-5-3-2 | Validate changes in a separate environment before production | 1,2 | - | CM-4 | PR.PS | high |
| 1-5-3-3 | Validate replacement devices for cybersecurity before operational use | 1,2 | - | CM-4, SR-11 | PR.PS | medium |
| 1-5-3-4 | Restrict and control emergency or exceptional changes | 1,2,3 | - | CM-3 | PR.PS | medium |
| 1-5-3-5 | Detect configuration and asset changes automatically | 1,2 | SR 3.4, SR 7.8 | CM-3, CM-8 | DE.CM | medium |
| 1-5-4 | Review change management cybersecurity requirements periodically | 1,2 | - | CM-1 | GV.OV | medium |

## 1-6 Periodical Cybersecurity Review and Audit

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 1-6-1 | Cybersecurity function reviews OTCC implementation at least annually | 1,2,3 | - | CA-2, CA-7 | GV.OV | high |
| 1-6-2 | Independent party reviews OTCC implementation at least every three years | 1,2,3 | - | CA-2 | GV.OV | high |

## 1-7 Cybersecurity in Human Resources

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 1-7-1 | Screen or vet personnel before granting OT/ICS access | 1,2 | - | PS-3 | GV.RR | high |
| 1-7-2 | Review HR cybersecurity requirements periodically | 1,2 | - | PS-1 | GV.OV | medium |

## 1-8 Cybersecurity Awareness and Training Program

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 1-8-1 | Awareness program covers secure and safe interaction with OT/ICS assets | 1,2,3 | - | AT-2 | PR.AT | high |
| 1-8-2 | Training program for OT/ICS personnel to include the following | 1,2 | - | AT-3 | PR.AT | high |
| 1-8-2-1 | Role-specific OT/ICS cybersecurity training and qualifications | 1,2 | - | AT-3 | PR.AT | high |
| 1-8-2-2 | Encourage participation in specialized OT security groups and organizations | 1,2 | - | PM-15 | PR.AT | high |

## 2-1 Asset Management

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 2-1-1 | OT/ICS asset management requirements to include the following | 1,2,3 | SR 7.8 | CM-8 | ID.AM | high |
| 2-1-1-1 | Maintain an electronic OT/ICS asset inventory and review it periodically | 1,2,3 | SR 7.8 | CM-8 | ID.AM | high |
| 2-1-1-2 | Collect asset inventory information automatically | 1 | SR 7.8 | CM-8 | ID.AM | high |
| 2-1-1-3 | Store the asset inventory securely | 1 | - | CM-8, SC-28 | ID.AM, PR.DS | medium |
| 2-1-1-4 | Identify asset owners and involve them across the inventory lifecycle | 1,2 | - | CM-8 | ID.AM | high |
| 2-1-1-5 | Document and approve a criticality rating for every asset | 1,2 | - | RA-2, CM-8 | ID.AM | high |
| 2-1-2 | Review asset management requirements periodically | 1,2 | - | CM-1 | GV.OV | medium |

## 2-2 Identity and Access Management

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 2-2-1 | OT/ICS identity and access management requirements to include the following | 1,2,3 | SR 1.1, SR 1.3 | AC-2, IA-2 | PR.AA | high |
| 2-2-1-1 | Manage OT/ICS identities centrally and separately from IT | 1 | SR 1.3, SR 1.4 | AC-2, IA-4 | PR.AA | medium |
| 2-2-1-2 | Manage service accounts securely and separately from interactive logins | 1,2 | SR 1.2 | AC-2, IA-9 | PR.AA | medium |
| 2-2-1-3 | Change, disable or remove default credentials | 1,2,3 | SR 1.5 | IA-5 | PR.AA | high |
| 2-2-1-4 | Manage session authenticity, account lockout and timeouts | 1 | SR 1.11, SR 2.5, SR 2.6, SR 3.8 | AC-7, AC-11, AC-12, SC-23 | PR.AA | high |
| 2-2-1-5 | Prevent automatic disabling or removal of OT/ICS service accounts (monitoring systems excepted) | 1 | SR 1.11 | AC-7 | PR.AA | medium |
| 2-2-1-6 | Require dual approval and explicit elevation for sensitive actions | 1 | SR 2.1 | AC-3, AC-6 | PR.AA | medium |
| 2-2-1-7 | Restrict, risk-assess, protect with MFA and monitor remote access | 1,2 | SR 1.13, SR 2.6 | AC-17, IA-2 | PR.AA | high |
| 2-2-1-8 | Enforce strong password standards | 1,2 | SR 1.7 | IA-5 | PR.AA | high |
| 2-2-1-9 | Store OT asset passwords in a secure mechanism | 1 | SR 1.5 | IA-5 | PR.AA | medium |
| 2-2-1-10 | Review access after incidents, role changes or architecture changes | 1,2 | SR 1.3 | AC-2 | PR.AA | medium |
| 2-2-1-11 | Revoke access as soon as it is no longer needed | 1,2 | SR 1.3 | AC-2, PS-4 | PR.AA | high |
| 2-2-2 | Review identity and access management requirements periodically | 1,2 | - | AC-1, IA-1 | GV.OV | medium |

## 2-3 System and Processing Facilities Protection

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 2-3-1 | OT/ICS system protection requirements to include the following | 1,2,3 | SR 3.2, SR 7.6, SR 7.7 | SI-3, CM-6, CM-7 | PR.PS | high |
| 2-3-1-1 | Keep malware and advanced threat protection up to date | 1,2 | SR 3.2 | SI-3 | PR.PS, DE.CM | high |
| 2-3-1-2 | Review and harden security configurations periodically | 1 | SR 7.6 | CM-2, CM-6 | PR.PS | high |
| 2-3-1-3 | Apply patches and upgrades periodically per vendor guidance | 1 | - | SI-2 | PR.PS | high |
| 2-3-1-4 | Apply least privilege and least functionality | 1,2 | SR 2.1, SR 7.7 | AC-6, CM-7 | PR.AA, PR.PS | high |
| 2-3-1-5 | Keep SIS controllers in the correct, tamper-resistant operating mode | 1,2 | - | CM-5 | PR.PS | low |
| 2-3-1-6 | Use application allowlisting or equivalent controls | 1,2 | SR 3.2 | CM-7 | PR.PS | medium |
| 2-3-1-7 | Dedicate, segment and harden engineering workstations and HMIs | 1 | SR 5.1, SR 7.7 | CM-7, SC-7, AC-6 | PR.PS | medium |
| 2-3-1-8 | Scan external media in an isolated environment before use | 1,2 | SR 2.3, SR 3.2 | SI-3, MP-2 | PR.PS | medium |
| 2-3-1-9 | Restrict external media in production unless securely managed | 1,2,3 | SR 2.3 | MP-7 | PR.PS | high |
| 2-3-1-10 | Protect logs and critical files from tampering or deletion | 1 | SR 3.9, SR 3.4 | AU-9, SI-7 | PR.DS | high |
| 2-3-1-11 | Detect and analyze unauthorized software, scripts and changes | 1,2 | SR 3.4 | SI-7, CM-7, SI-4 | DE.CM | medium |
| 2-3-1-12 | Detect and analyze new sessions and command execution | 1,2 | SR 2.8, SR 6.2 | AU-12, SI-4 | DE.CM | medium |
| 2-3-1-13 | Detect and analyze direct communication with external hosts | 1,2,3 | SR 5.2, SR 6.2 | SI-4, SC-7 | DE.CM | medium |
| 2-3-2 | Review system protection requirements periodically | 1,2 | - | CM-1, SI-1 | GV.OV | medium |

## 2-4 Network Security Management

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 2-4-1 | OT/ICS network security requirements to include the following | 1,2,3 | SR 5.1, SR 5.2 | SC-7, AC-4 | PR.IR | high |
| 2-4-1-1 | Segment the OT/ICS environment logically or physically from other networks | 1,2,3 | SR 5.1 | SC-7, AC-4 | PR.IR | high |
| 2-4-1-2 | Segment zones by level and route traffic through choke points | 1 | SR 5.1, SR 5.2 | SC-7, AC-4 | PR.IR | high |
| 2-4-1-3 | Segment Safety Instrumented Systems from other OT/ICS networks | 1,2,3 | SR 5.1 | SC-7, SC-3 | PR.IR | high |
| 2-4-1-4 | Restrict wireless and use it only when secured | 1,2 | SR 1.6, SR 2.2 | AC-18 | PR.IR | high |
| 2-4-1-5 | Segment wireless networks from OT/ICS networks | 1,2 | SR 5.1, SR 1.6 | AC-18, SC-7 | PR.IR | medium |
| 2-4-1-6 | Minimize communications, services and connections between zones | 1,2,3 | SR 5.2, SR 7.7 | SC-7, CM-7 | PR.IR | medium |
| 2-4-1-7 | Do not expose remote authentication or access services on external-facing hosts | 1,2,3 | SR 1.13, SR 5.2 | SC-7, AC-17 | PR.IR | medium |
| 2-4-1-8 | Expose only authorized business-critical services to OT networks; limit vulnerable services | 1,2,3 | SR 7.7, SR 5.2 | CM-7, SC-7 | PR.IR | medium |
| 2-4-1-9 | Route corporate-to-OT access through a hardened jump host in a DMZ | 1,2 | SR 1.13, SR 5.2 | SC-7, AC-17 | PR.IR | high |
| 2-4-1-10 | Connect DMZ remote access only when needed, with MFA and session recording | 1,2 | SR 1.13, SR 2.6, SR 2.8 | AC-17, IA-2, AU-14 | PR.AA | medium |
| 2-4-1-11 | Use proxies for all machine-to-machine traffic between corporate and OT zones | 1,2 | SR 5.2 | SC-7 | PR.IR | medium |
| 2-4-1-12 | Use dedicated gateways between OT and corporate networks | 1 | SR 5.2 | SC-7 | PR.IR | high |
| 2-4-1-13 | Host systems that need corporate services in a dedicated DMZ | 1,2,3 | SR 5.1, SR 5.2 | SC-7 | PR.IR | high |
| 2-4-1-14 | Restrict industrial protocols and ports to the minimum needed | 1,2,3 | SR 7.7, SR 5.2 | CM-7, SC-7 | PR.IR, PR.PS | high |
| 2-4-1-15 | Use vendor-certified patches tested in a separate environment first | 1,2 | - | SI-2, CM-4 | PR.PS | medium |
| 2-4-1-16 | Document and maintain network architecture, data flows and dependencies | 1,2,3 | SR 7.6 | PL-2, CM-2, AC-4 | ID.AM | high |
| 2-4-2 | Review network security requirements periodically | 1,2 | - | SC-1 | GV.OV | medium |

## 2-5 Mobile Devices Security

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 2-5-1 | Mobile device security requirements to include the following | 1,2 | SR 2.3 | AC-19 | PR.PS | high |
| 2-5-1-1 | Restrict mobile device use with risk assessment and time-limited approval | 1,2 | SR 2.3 | AC-19 | PR.PS | medium |
| 2-5-1-2 | Harden, patch and scan mobile devices; use them only as intended | 1,2 | SR 2.3, SR 3.2 | AC-19, CM-6, SI-3 | PR.PS | medium |
| 2-5-1-3 | Allow only approved mobile devices to connect to OT | 1,2 | SR 2.3 | AC-19 | PR.AA | medium |
| 2-5-1-4 | Manage mobile devices centrally (MDM) | 1 | - | AC-19 | PR.PS | medium |
| 2-5-1-5 | Encrypt mobile devices that access OT assets | 1 | SR 4.1 | AC-19, SC-28 | PR.DS | high |
| 2-5-2 | Review mobile device security requirements periodically | 1,2 | - | AC-1 | GV.OV | medium |

## 2-6 Data and Information Protection

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 2-6-1 | OT/ICS data protection requirements to include the following | 1,2,3 | SR 4.1, SR 3.1 | SC-8, SC-28 | PR.DS | high |
| 2-6-1-1 | Protect data at rest and in transit according to classification | 1,2,3 | SR 4.1, SR 3.1 | SC-8, SC-28 | PR.DS | high |
| 2-6-1-2 | Use data leakage prevention for classified data | 1,2 | SR 4.1 | SC-7, AC-4 | PR.DS | medium |
| 2-6-1-3 | Securely wipe OT asset data before decommissioning | 1,2 | SR 4.2 | MP-6 | PR.DS | high |
| 2-6-1-4 | Limit and strictly control use of OT data outside production | 1 | SR 4.1 | AC-4 | PR.DS | low |
| 2-6-2 | Review data protection requirements periodically | 1,2 | - | SC-1, MP-1 | GV.OV | medium |

## 2-7 Cryptography

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 2-7-1 | Use cryptography in line with the National Cryptographic Standard (NCS-1:2020) | 1,2,3 | SR 4.3 | SC-12, SC-13 | PR.DS | high |
| 2-7-2 | Review cryptography requirements periodically | 1,2 | - | SC-1 | GV.OV | medium |

## 2-8 Backup and Recovery Management

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 2-8-1 | OT/ICS backup requirements to include the following | 1,2,3 | SR 7.3 | CP-9 | PR.DS | high |
| 2-8-1-1 | Back up all OT assets to central and offline storage | 1,2,3 | SR 7.3 | CP-9 | PR.DS | high |
| 2-8-1-2 | Include critical configurations and engineering files in backups | 1,2,3 | SR 7.3 | CP-9 | PR.DS | high |
| 2-8-1-3 | Set backup frequency by asset classification and risk | 1,2,3 | SR 7.3 | CP-9 | PR.DS | medium |
| 2-8-1-4 | Secure access to, storage of and transfer of backups and media | 1,2,3 | SR 7.3, SR 4.1 | CP-9, MP-4, MP-5 | PR.DS | medium |
| 2-8-2 | Review backup requirements periodically | 1,2 | - | CP-1 | GV.OV | medium |

## 2-9 Vulnerabilities Management

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 2-9-1 | OT/ICS vulnerability management requirements to include the following | 1,2,3 | - | RA-5 | ID.RA | high |
| 2-9-1-1 | Scope vulnerability assessments to avoid production impact | 1,2,3 | - | RA-5 | ID.RA | medium |
| 2-9-1-2 | Remediate critical, high-risk vulnerabilities in a timely way | 1 | - | SI-2, RA-5 | ID.RA, PR.PS | high |
| 2-9-1-3 | Assess OT/ICS vulnerabilities periodically | 1,2,3 | - | RA-5 | ID.RA | high |
| 2-9-2 | Review vulnerability management requirements periodically | 1,2 | - | RA-1 | GV.OV | medium |

## 2-10 Penetration Testing

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 2-10-1 | OT/ICS penetration testing requirements to include the following | 1,2,3 | - | CA-8 | ID.RA, ID.IM | high |
| 2-10-1-1 | Cover OT networks in scope, using qualified testers | 1 | - | CA-8 | ID.RA | medium |
| 2-10-1-2 | Avoid production impact or test in an identical environment | 1 | - | CA-8 | ID.RA | medium |
| 2-10-1-3 | Run OT/ICS penetration tests periodically | 1,2,3 | - | CA-8 | ID.RA | high |
| 2-10-1-4 | Define passive alternatives where active testing could affect production | 1 | - | CA-8, RA-5 | ID.RA | medium |
| 2-10-2 | Review penetration testing requirements periodically | 1 | - | CA-1 | GV.OV | medium |

## 2-11 Cybersecurity Event Logs and Monitoring Management

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 2-11-1 | OT/ICS logging and monitoring requirements to include the following | 1,2,3 | SR 2.8, SR 6.1, SR 6.2 | AU-2, AU-6, SI-4 | DE.CM, DE.AE | high |
| 2-11-1-1 | Enable event logs and audit trails on all OT assets | 1,2,3 | SR 2.8 | AU-2, AU-12 | PR.PS | high |
| 2-11-1-2 | Detect and log failed access attempts to monitoring systems | 1,2,3 | SR 2.8, SR 1.11 | AC-7, AU-2 | DE.CM | medium |
| 2-11-1-3 | Review logs and audit trails continuously and in depth | 1 | SR 6.1, SR 6.2 | AU-6 | DE.AE | high |
| 2-11-1-4 | Monitor and analyze user behavior (UBA) | 1 | - | AC-2, SI-4 | DE.CM, DE.AE | medium |
| 2-11-1-5 | Detect program uploads and downloads on OT assets, including SIS | 1 | SR 2.8, SR 6.2 | SI-4, AU-2, CM-3 | DE.CM | medium |
| 2-11-1-6 | Monitor all remote access sessions | 1,2 | SR 2.8, SR 6.2 | AC-17, AU-14 | DE.CM | high |
| 2-11-1-7 | Detect and analyze malicious events | 1,2,3 | SR 6.2 | SI-4 | DE.AE, DE.CM | high |
| 2-11-1-8 | Alert when new or unauthorized devices connect | 1,2,3 | SR 6.2 | CM-8, SI-4 | DE.CM | high |
| 2-11-1-9 | Tune SIEM alerts with OT threat intelligence | 1 | - | PM-16, SI-4 | DE.AE, ID.RA | medium |
| 2-11-1-10 | Monitor boundary access points and external connections | 1,2,3 | SR 6.2, SR 5.2 | SI-4, SC-7 | DE.CM | high |
| 2-11-2 | Review logging and monitoring requirements periodically | 1,2 | - | AU-1, SI-1 | GV.OV | medium |

## 2-12 Cybersecurity Incident and Threat Management

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 2-12-1 | OT/ICS incident and threat management requirements to include the following | 1,2,3 | - | IR-1, IR-4, IR-8 | RS.MA | high |
| 2-12-1-1 | Align OT incident response plans with organizational plans | 1,2,3 | - | IR-8 | RS.MA | high |
| 2-12-1-2 | Perform formal incident response and root cause analysis | 1,2,3 | - | IR-4 | RS.MA, RS.AN | high |
| 2-12-1-3 | Define the sequence of steps to restore normal operations | 1,2,3 | SR 7.4 | IR-4, CP-10 | RC.RP | medium |
| 2-12-1-4 | Establish an incident communications plan | 1,2,3 | - | IR-6, IR-8 | RS.CO | high |
| 2-12-1-5 | Include SIS and OT recovery in response and continuity plans | 1 | SR 7.4 | IR-8, CP-2, CP-10 | RC.RP | medium |
| 2-12-1-6 | Train all relevant personnel in incident response | 1,2,3 | - | IR-2 | PR.AT | high |
| 2-12-1-7 | Run cyber-attack simulation exercises periodically | 1,2 | - | IR-3 | ID.IM | high |
| 2-12-1-8 | Use threat intelligence to identify TTPs targeting OT | 1 | - | PM-16, RA-10 | ID.RA | medium |
| 2-12-2 | Review incident and threat management requirements periodically | 1,2 | - | IR-1 | GV.OV | medium |

## 2-13 Physical Security

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 2-13-1 | OT/ICS physical security requirements to include the following | 1,2,3 | - | PE-2, PE-3 | PR.AA | high |
| 2-13-1-1 | Keep lists of personnel authorized for sensitive OT locations | 1,2,3 | - | PE-2 | PR.AA | high |
| 2-13-1-2 | Use real-time intrusion alarms and surveillance with defined response | 1 | - | PE-6 | DE.CM | high |
| 2-13-1-3 | Monitor physical access points and perimeters continuously | 1,2,3 | - | PE-3, PE-6 | DE.CM | high |
| 2-13-1-4 | Lock cabinets that contain control systems or sensitive assets | 1,2,3 | - | PE-3 | PR.AA | medium |
| 2-13-1-5 | Strictly limit physical access to all OT assets, including SIS | 1,2 | - | PE-3 | PR.AA | high |
| 2-13-1-6 | Keep visitor access records for restricted OT locations | 1,2,3 | - | PE-8 | PR.AA | high |
| 2-13-1-7 | Monitor contractor and vendor work | 1,2 | - | PE-3, MA-5 | DE.CM | medium |
| 2-13-1-8 | Train security guards on OT physical security duties | 1,2,3 | - | AT-3 | PR.AT | medium |
| 2-13-1-9 | Test physical security periodically, e.g. social engineering exercises | 1,2 | - | CA-8 | ID.IM | medium |
| 2-13-2 | Review physical security requirements periodically | 1,2 | - | PE-1 | GV.OV | medium |

## 3-1 Cybersecurity Resilience Aspects of Business Continuity Management (BCM)

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 3-1-1 | OT/ICS cybersecurity resilience requirements to include the following | 1,2,3 | SR 7.4 | CP-2 | RC.RP | high |
| 3-1-1-1 | Define the activities needed to keep minimum OT operations running | 1,2,3 | - | CP-2 | RC.RP | medium |
| 3-1-1-2 | Provide redundant OT networks, connections and devices based on risk | 1,2 | SR 7.1 | CP-8, SC-36 | PR.IR | medium |
| 3-1-1-3 | Include OT in BCP, BIA, RTO and RPO | 1,2,3 | - | CP-2 | GV.OC, RC.RP | medium |
| 3-1-1-4 | Include OT in the disaster recovery plan | 1,2,3 | SR 7.4 | CP-2, CP-10 | RC.RP | high |
| 3-1-1-5 | Fail to a safe state after cyber-caused failures | 1,2,3 | SR 3.6 | SC-24, SI-17 | PR.IR | high |
| 3-1-1-6 | Test OT recovery plans and run tabletop exercises periodically | 1,2 | - | CP-4 | ID.IM | high |
| 3-1-2 | Review resilience requirements periodically | 1,2 | - | CP-1 | GV.OV | medium |

## 4-1 Third-Party Cybersecurity

| OTCC | Topic | Levels | IEC 62443-3-3 | NIST SP 800-53r5 (800-82r3 overlay) | NIST CSF 2.0 | Confidence |
|---|---|---|---|---|---|---|
| 4-1-1 | OT/ICS third-party cybersecurity requirements to include the following | 1,2,3 | - | SR-3, SA-4, SA-9 | GV.SC | high |
| 4-1-1-1 | Include cybersecurity requirements across OT procurement | 1,2,3 | - | SA-4, SR-5 | GV.SC | high |
| 4-1-1-2 | Define requirements for evaluating, selecting and sharing information with third parties | 1,2 | - | SR-6, SA-9 | GV.SC | medium |
| 4-1-1-3 | Require vendors to follow a documented secure development lifecycle | 1,2 | - | SA-15, SA-8 | GV.SC, PR.PS | high |
| 4-1-1-4 | Assess and audit third-party providers periodically | 1 | - | SR-6, SA-9 | GV.SC | high |
| 4-1-2 | Review third-party cybersecurity requirements periodically | 1,2 | - | SR-1, SA-1 | GV.OV | medium |
