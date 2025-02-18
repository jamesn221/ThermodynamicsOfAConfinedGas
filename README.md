# Example of Markdown syntax - here is Heading Level 1
## Heading Level 2
### Heading Level 3

We can create lists with bullet points:
* Here is a bullet - each line starts with an asterisk `*` or a `-` or a `+`.
* Here is another bullet.

We can create numbered lists: just start each line with a number and a full stop
1. Item 1.
2. Item 2.
3. Item 3.

We can even nest our lists by indenting
* Top level
    - Next level
    - One more at this level
* Back to the top level

We can style the text using *italics (surround the text with single asterisks)* and with **bold (surround the text with double asterisks)**.

We can add equations inline $y = mx+c$ or put them separately on their own line:

$$
y = ax^2 + bx +c
$$

We can add inline quotes by adding an angle bracket - for example:
This text is not a quote.
> But this text is a quote

You can put code emphasis into text where it won't be formatted, so for example if we wanted to give the name of a Python code file we could say: to run the energy conservation test execute `python3 tests/energy_conservation.py`.  We can do the same in bigger blocks:

```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-1.0, 1.0, 20)
y = np.sin(x)
plt.plot(x,y)
plt.show()
```

We can write a link to a website via putting the link text in square brackets `[ ]` and the URL in regular brackets `( )` for example [Lancaster University](www.lancaster.ac.uk).

See more at [Github's writing Markdown](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) pages.