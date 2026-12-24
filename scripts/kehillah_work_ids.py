"""The number of each work of the catalogue in the study rules, the readers' lists and the picture strips.

A work's number is its place in the catalogue's order. work_authored_01 stands for any book written in
play; until 2026-12-24 there were a hundred such places, so the works after it keep the numbers they had
(saves remember a course of study by number).
"""
PLACEHOLDER = "work_authored_01"
def numbered(order):
    i = 0
    for key in order:
        i += 1
        yield i, key
        if key == PLACEHOLDER: i += 99
