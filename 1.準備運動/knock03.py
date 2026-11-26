# -*- coding: utf-8 -*-


s = "Now I need a drink, alcoholic of course, after the heavy lectures involving quantum mechanics."

words = s.split()
result = [len(word.strip(",.")) for word in words]
print(result)