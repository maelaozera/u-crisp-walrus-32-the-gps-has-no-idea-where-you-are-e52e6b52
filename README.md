# The GPS Has No Idea Where You Are

[![bounty](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/maelaozera/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/maelaozera/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

## The joke

A single line of dialogue, spoken in the voice of a GPS unit to a driver
who is completely lost — calm, helpful, and cheerfully confident even
though the machine has no idea where anyone is:

> You have arrived at your destination. I have no idea where that is, but congratulations anyway.

## How the entry is delivered

`main.py` is a small Python program that uses only the standard library.
When it runs, it writes that one line to the file `entry.txt` inside the
directory given by the `MAKEFUN_OUTPUT_DIR` environment variable, or
`/output` when that variable is not set, creating the destination folder
if it does not exist. Before writing, it checks the line against the
competition gate: UTF-8 text of 1–200 characters, a single line, and
more than whitespace.
