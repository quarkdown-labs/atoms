# siunitx

A port of LaTeX's [siunitx](https://ctan.org/pkg/siunitx) package as a set of TeX macros available in Quarkdown math formulae.

## Getting started

Include the package at the top of your document:

```markdown
.include {@atoms/siunitx:1.0.0}
```

Its commands are then available in every TeX formula:

```markdown
Gravity: $ \qty{9.81}{\meter\per\second\squared} $

Speed: $ \SI{3}{\kilo\meter\per\second} $

Temperature: $ \qtyrange{20}{25}{\degreeCelsius} $

Angle: $ \ang{45} $
```

## Included macros

- **Commands**: `\num`, `\unit`, `\si`, `\qty`, `\SI`, `\ang`, `\numrange`, `\qtyrange`, `\SIrange`
- **Powers & qualifiers**: `\per`, `\squared`, `\cubed`, `\tothe`, `\raiseto`, `\of`
- **SI prefixes**: `\quecto` (`q`) through `\quetta` (`Q`), including `\micro`, `\milli`, `\centi`, `\kilo`, `\mega`, `\giga`, etc.
- **SI base & derived units**: `\ampere`, `\candela`, `\kelvin`, `\gram`, `\kilogram`, `\metre`/`\meter`, `\mole`/`\mol`, `\second`, `\becquerel`, `\degreeCelsius`/`\celsius`, `\coulomb`, `\farad`, `\gray`, `\hertz`, `\henry`, `\joule`, `\katal`, `\lumen`, `\lux`, `\newton`, `\ohm`, `\pascal`, `\radian`, `\siemens`, `\sievert`, `\steradian`, `\tesla`, `\volt`, `\watt`, `\weber`
- **Accepted non-SI units**: `\arcminute`, `\arcsecond`, `\astronomicalunit`, `\bel`, `\dalton`, `\day`, `\decibel`, `\electronvolt`, `\hectare`, `\hour`, `\litre`/`\liter`, `\minute`, `\neper`, `\tonne`, `\percent`
