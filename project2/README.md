# CSCE 2120 Project Part 2: Can Height Predict a Pokémon's Weight?

## Step 1: My guesses

To preface my knowledge on pokemon is very little...:
| Before looking at the weights | My guess | Why I chose it |
|---|---|---|
| Lightest Pokémon | Litten | I played this one pokemon game with a friend and litten was a starter. I remember it being very strong but also small |
| Heaviest Pokémon | Venusaur | Venusaur is a heavyweight to my knowledge. Whenever I was in elementary school I had a Bulbasaur card and I knew he evolved into Venasaur. Venasaur is large and in charge |

## Step 2: My three-Pokémon fit

My function returned an intercept of **2.0000 kg** and a slope of **1.0000 kg per dm**.

| Pokémon | Height (dm) | Recorded weight (kg) | My fitted weight (kg) |
|---|---:|---:|---:|
| Pikachu | 4 | 6.0 | 6.0 |
| Charmander | 6 | 8.5 | 8.0 |
| Clefairy | 6 | 7.5 | 8.0 |

Despite Charmander and Clefairy having the same height, they have differentm weight. Thus the function predicts that they are the same weight, since its based off of the height. The direct least-squares method was used. The mean height, mean weight, and a loop computed the centered sums for the slope and intercept.

![My fit for the three sample Pokémon](sample_fit.png)

## Step 3: My full-dataset results

### Recorded weights

| Result from the CSV | Weight (kg) | All Pokémon tied at this weight |
|---|---:|---|
| Minimum | 0.1 | ghastly/haunter/flebebe/cosmog/kartana |
| Maximum | 999.9 | cosmoem/celesteela |

I was way off as I expected... I didnt consider that gaseous types are going to be incredibly lightweight (not that I know any of these types). Cosmoem and celesteela seem like some sort of space giant creatures, so it makes sense that they are very heavy. Litten is 4.3 kg, and Venasaur is 100.0 kg. So way off!

Step 2's fit_line function worked for the full dataset. An intercept of -7.4726 and a slope of 6.1451 was produced. The function accounted for scalability because it takes the length of the input

### Solver comparison

| Fit on the full dataset | Intercept (kg) | Slope (kg per dm) | Time (ms per fit) |
|---|---:|---:|---:|
| My Python function | -7.4726 | 6.1451 | 0.1079 |
| NumPy least squares | -7.4726 | 6.1451 | 0.0350 |

Although both implementations produced the same intercept and slope, my function took 0.1079 ms per fit, while NumPy took 0.0350 ms per fit. NumPy is probably way better programmed, using better optimized algorithms and maybe better design for the intepretation step. There are techniques which work in pre-compiled routines which reduce overhead.

### Where the line missed

| Residual extreme | Pokémon | Recorded (kg) | Fitted (kg) | Signed residual (kg) |
|---|---|---:|---:|---:|
| Largest positive | cosmoem | 999.9 | -1.3275 | +1001.2275 |
| Most negative | dondozo | 220.0 | 729.9376 | -509.9376 |

Cosmoem has the largest positive residual. Dondozo has the largest negative residual. Cosmoem's weight was underestimated by 1001.2275kg, while Dondozo's was overestimated by 509.9376kg. The sign tells us that the estimation is above (+) or below (-) the fitted line. Cosmoem and Celesteela are the heaviest pokemon in the dataset, but Celesteela does not have the largest positive residual. Therefore, 1 of the 2 heaviest pokemon are underestimated most.

![My NumPy fit for the full dataset](full_fit.png)

## How to run my program

From `project2/`, run: `python3 main.py`.

## Credits and assistance

- Data: course CSV adapted from [PokéAPI's Pokémon table](https://github.com/PokeAPI/pokeapi/blob/master/data/v2/csv/pokemon.csv). Plotting helper: supplied with the project.
- Assistance: ChatGPT assisted in utility (timing the functions, managing the CSV) as well as clarifying the potential differences of NumPy's time to mine. No write privileges, except for the execution time and CSV managment, were used from AI.
