# Scientific Calculator

A simple scientific calculator made with Python. It has a dark theme and can do basic math plus advanced functions like trigonometry and logarithms.

## What You Need

- Python 3.6 or newer (comes with most computers)
- No other programs needed!

## How to Run

1. Open your command prompt or terminal
2. Go to the calculator folder:
   ```bash
   cd scientific_calculator
   ```
3. Run the calculator:
   ```bash
   python main.py
   ```

## Calculator Features

### Basic Math
- Add (+), subtract (-), multiply (*), divide (/)
- Numbers 0-9 and decimal point (.)
- Clear everything (C button)
- Delete last character (DEL button)
- Calculate answer (= button)

### Scientific Functions
- **sin( )** - sine (in degrees)
- **cos( )** - cosine (in degrees)
- **tan( )** - tangent (in degrees)
- **log( )** - logarithm (base 10)
- **ln( )** - natural logarithm
- **sqrt( )** - square root
- **x²** - square a number
- **xʸ** - power (like 2^3)
- **π** - pi (3.14159...)
- **e** - Euler's number (2.718...)

### Extra Features
- **ANS** - Use your last answer in new calculations
- **HIST** - See all your past calculations
- **( )** - Parentheses for complex math

## How to Use

### Basic Examples
- `2 + 3 =` → 5
- `10 - 4 =` → 6
- `5 * 6 =` → 30
- `8 / 2 =` → 4

### Scientific Examples
- `sin(30) =` → 0.5
- `cos(60) =` → 0.5
- `sqrt(16) =` → 4
- `log(100) =` → 2
- `2 xʸ 3 =` → 8 (2 cubed)
- `3.14 * π =` → 9.86...

### Using History
- Press **HIST** to see all your calculations
- Press **ANS** to use your last answer
- Your history saves automatically

## Project Files

```
scientific_calculator/
├── main.py          # Starts the calculator
├── ui/              # User interface code
├── logic/           # Math calculation code
├── utils/           # Extra helper code
└── README.md        # This file
```

## Tips

- Use parentheses for complex calculations: `(2 + 3) * 4 =`
- Trigonometry functions work in degrees (not radians)
- If you make a mistake, use DEL to fix it
- The calculator shows "Error" for impossible math

Have fun calculating! 🧮

           