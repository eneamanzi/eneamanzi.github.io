---
layout: page
title: "APIGuard Assurance"
description: "Development of an API-agnostic, contract-driven tool for REST API security assurance, with a particular focus on semantic security violations that traditional functional and syntactic testing does not capture."
img:
importance: 10
category: Academic
permalink: /projects/apiguard-assurance/
cv_id: apiguard-assurance
toc:
  sidebar: left
---

{% include cv_project_course.liquid %}

## Overview

APIGuard Assurance checks whether a REST API actually enforces the security controls it is expected to enforce. It needs no access to the source code: it works from the OpenAPI specification of the API and a configuration file, so the same tests can run on different APIs.

It started as my Master's thesis project at the SESAR Lab, and I extended it after the thesis. The approach is described in [_Security Assurance for Modern Big Data APIs_]({{ '/publications/' | relative_url }}) (ITADATA 2026).

## How it works

1. **Read the contract.** The tool loads the OpenAPI specification (Swagger 2.0 or OpenAPI 3.x) and lists the operations to assess.
2. **Run the tests.** Tests run one at a time and in a fixed order, so that a run can be repeated.
3. **Judge the responses.** Each test compares what it observes with its own _oracle_, the source of truth for that control: for example the specification, or the gateway configuration.
4. **Report.** The result is an exit code that a CI/CD pipeline can read, an HTML report, a JSON report and the HTTP transactions behind the findings.

The tool reports the differences from what is expected. Deciding whether a difference is intended is left to the analyst.

## What it checks

There are 31 tests, 28 native and 3 based on external tools (ffuf, testssl.sh and Schemathesis), grouped into 8 security domains:

| Domain         | Examples                                               |
| -------------- | ------------------------------------------------------ |
| Inventory      | Undocumented paths, deprecated operations still served |
| Authentication | Missing, invalid, expired or revoked credentials       |
| Authorization  | Access to functions and objects of other users         |
| Data integrity | Input validation, request signing                      |
| Availability   | Rate limits, timeouts, request size limits             |
| Visibility     | Request logging                                        |
| Configuration  | Information disclosure, security headers               |
| Business logic | Server-side request forgery, race conditions, webhooks |

Each test also declares the access it needs:

- **Black box:** only the network and the specification.
- **Grey box:** the credentials of a normal user.
- **White box:** an administrator account or the gateway configuration.

## Implementation

{% include cv_project_highlights.liquid %}
