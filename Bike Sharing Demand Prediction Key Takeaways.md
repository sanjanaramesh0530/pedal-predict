# Bike Sharing Demand Prediction: Key Takeaways

Demo project, explained in plain language

## What the project does

It predicts how many bikes people are likely to rent at a given time. It learns from past rental records in the UCI Bike Sharing Dataset, where each record notes things such as the hour, day, season, weather and temperature, along with how many bikes were rented.

Such a forecast can help a rental company decide when and where it needs more bikes ready.

## How it works

1. **Collect the data.** Start with past rental records.
2. **Check and tidy it.** Look for gaps or odd values, and remove anything that gives away the answer.
3. **Explore it.** Use charts to see when demand rises and falls.
4. **Split it.** Keep some records aside to test the model later.
5. **Train a model.** The final choice was a Random Forest, built with Python and scikit-learn.
6. **Share it.** The project is available as a website, pedal-predict, made with Streamlit.

## Key takeaways

- **The data matters as much as the model.** A model can only learn patterns that the records contain.
- **Time and weather are sensible clues.** Commuting hours, holidays and rain can all change how many people ride.
- **A Random Forest is many decision trees working together.** Each tree makes a guess and the average is the answer, which is usually steadier than relying on one tree.
- **Test on data the model has not seen.** Otherwise it may look good only because it memorised the examples.
- **A website makes the work usable.** People can try the prediction without reading any code.

## Things to watch out for

- **Hidden answers.** In this dataset, the counts of casual and registered riders add up to the total. If they are used as inputs, the score looks excellent but means nothing.
- **Peeking at the future.** For forecasting, it is fairer to train on earlier dates and test on later ones than to mix them randomly.
- **Old data.** The records cover 2011 and 2012 in Washington, D.C., so the results may not suit another city or today.

## Ideas for the actual project

- Start by writing down the question and who will use the answer.
- Begin with a very simple guess, such as the average for that hour, so there is something to beat.
- Report the error in everyday terms, for example how many bikes the prediction is off by on average.
- Note each change you try and what happened to the score.
- Say clearly what the model cannot do.
