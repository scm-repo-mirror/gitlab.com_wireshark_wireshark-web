# Main Wireshark Web Site

This repository contains the following:

- README.md: This file

- bin: Support scripts

- site: Current site assets built using Mynt

- .gitlab-ci.yml: GitLab CI

- astro.config.mjs, package.json, public, scripts, src, tsconfig.json, tslint.json, yarn.lock: Future site assets built using Astro


## Include how to run the server locally
Run `yarn` to install necessary packages

Run `yarn dev` to start the development server.

## Keep track of current progress

## History

The Wireshark web site (and the Ethereal site before that) has used templating almost from its inception.
It orignally used [GNU m4](https://en.wikipedia.org/wiki/M4_(computer_language)), then the [Website Meta Language](https://thewml.github.io/), then [Mynt](https://github.com/uhnomoli/mynt).