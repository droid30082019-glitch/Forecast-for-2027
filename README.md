<a id="top"></a>

<h1 id="run">Термінальні команди для запуску</h1>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
Спочатку створіть віртуальне середовище й активуйте його, потім встановіть бібліотеки та запустіть програму.
</p>

<h1 id="run-eng">Terminal commands to run</h1>

<details>
<summary style="font-style: italic; font-size: 14px;">English translation</summary>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
First create a virtual environment and activate it, then install the libraries and start the program.
</p>

</details>

```bash
python -m venv venv

.\venv\Scripts\activate

pip install numpy pandas matplotlib scikit-learn

python main.py
```

<hr>

<h1 id="title">Прогнозування N. californicus на 2027 рік</h1>

<details>
<summary style="font-style: italic; font-size: 14px;">English translation</summary>

<h1>Forecast of N. californicus for 2027</h1>

</details>
<br>

<p style="font-size: 16px;">
Ми взяли дані за 2025 і 2026 роки, перевірили їх і привели до ладу. Потім на їхній основі спрогнозували наступний, 2027 рік. Щоб прогноз не виглядав ідеальним, ми додали коливання. Їх ми навчили на тому, як кількість шкідників змінювалася в попередні роки.
</p>

<details>
<summary style="font-style: italic; font-size: 14px;">English translation</summary>

<p style="font-size: 16px;">
We took the data for 2025 and 2026, checked it and cleaned it up. Then, based on it, we forecast the next year, 2027. So that the forecast does not look perfect, we added fluctuations. They were trained on how the number of pests changed in previous years.
</p>

</details>
<br>

<h1 id="navigation">Навігація</h1>
<ul style="font-size: 18px; line-height: 1.9;">
  <li>🖥️ <a href="#run">Термінальні команди для запуску</a></li>
  <li>⚙️ <a href="#how-it-works">Опис роботи коду</a></li>
  <li>🐛 <a href="#table1">Таблиця 1. Кількість шкідників по тижнях</a></li>
  <li>🌱 <a href="#table2">Таблиця 2. Врожай</a></li>
  <li>💰 <a href="#table3">Таблиця 3. Дохід</a></li>
</ul>

<h1 id="navigation-eng">Navigation</h1>
<details>
<summary style="font-size: 18px; font-weight: bold;">English translation</summary>

<ul style="font-size: 18px; line-height: 1.9;">
  <li>🖥️ <a href="#run-eng">Terminal commands to run</a></li>
  <li>⚙️ <a href="#how-it-works-eng">How the code works</a></li>
  <li>🐛 <a href="#table1-eng">Table 1. Number of pests by week</a></li>
  <li>🌱 <a href="#table2-eng">Table 2. Harvest</a></li>
  <li>💰 <a href="#table3-eng">Table 3. Income</a></li>
</ul>

</details>
<br>

[⬆ До початку сторінки](#top)

<h1 id="how-it-works">Опис роботи коду</h1>

<p style="text-align: justify; font-size: 18px; line-height: 1.7;">
Код працює поступово, крок за кроком.
</p>

<h1 id="how-it-works-eng">How the code works</h1>

<details>
<summary style="font-style: italic; font-size: 14px;">English translation</summary>

<p style="text-align: justify; font-size: 18px; line-height: 1.7;">
The code works gradually, step by step.
</p>

</details>
<br>

<h3 style="font-size: 20px;" id="step1">1. Отримали дані</h3>
<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
Для кожного року є таблиця: у ній сім тижнів і кількість шкідників для кожного варіанта обробки. Є біологічні варіанти, де працюють хижі кліщі, і контроль, де застосовували хімію. Ще є окрема таблиця з врожаєм по варіантах.
</p>

<h3 style="font-size: 20px;" id="step1-eng">1. Getting the data</h3>
<details>
<summary style="font-style: italic; font-size: 14px;">English translation</summary>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
For each year there is a table with seven weeks and the number of pests for each treatment variant. There are biological variants where predatory mites work, and a control where chemicals were used. There is also a separate table with the harvest for each variant.
</p>

</details>
<hr>

<h3 style="font-size: 20px;" id="step2">2. Перевірили дані</h3>
<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
Програма пройшла по кожній клітинці й шукала помилки: порожні місця, текст замість числа, від'ємні значення, однакові тижні, повторені рядки. Усе, що знайшла, записала у звіт. Тільки після цього ми працювали з даними далі.
</p>

<h3 style="font-size: 20px;" id="step2-eng">2. Checking the data</h3>
<details>
<summary style="font-style: italic; font-size: 14px;">English translation</summary>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
The program went through every cell and looked for errors: empty cells, text instead of a number, negative values, duplicate weeks, repeated rows. Everything it found was written to a report. Only after that did we continue working with the data.
</p>

</details>
<hr>

<h3 style="font-size: 20px;" id="step3">3. Обрали, що прогнозувати</h3>
<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
Взяли ту біологічну обробку, яка була в обидва роки, це <b>study2</b> (хижий кліщ N. californicus). Хімію не прогнозували: вона потрібна лише для порівняння.
</p>

<h3 style="font-size: 20px;" id="step3-eng">3. Choosing what to forecast</h3>
<details>
<summary style="font-style: italic; font-size: 14px;">English translation</summary>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
We took the biological treatment that was present in both years, which is <b>study2</b> (the predatory mite N. californicus). We did not forecast the chemical treatment: it is needed only for comparison.
</p>

</details>
<hr>

<h3 style="font-size: 20px;" id="step4">4. Знайшли закономірність</h3>
<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
Програма подивилась на два роки й навчилась бачити дві речі: як протягом сезону кількість шкідників спочатку росте, а потім спадає, і наскільки менше шкідників стає з кожним роком.
</p>

<h3 style="font-size: 20px;" id="step4-eng">4. Finding the pattern</h3>
<details>
<summary style="font-style: italic; font-size: 14px;">English translation</summary>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
The program looked at the two years and learned to see two things: how during the season the number of pests first grows and then falls, and how much fewer pests there are with each year.
</p>

</details>
<hr>

<h3 style="font-size: 20px;" id="step5">5. Спрогнозували 2027 рік</h3>
<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
За цією закономірністю порахували кількість шкідників на кожен із сімох тижнів. Окремою лінією додали коливання такої сили, як були в минулі роки.
</p>

<h3 style="font-size: 20px;" id="step5-eng">5. Forecasting 2027</h3>
<details>
<summary style="font-style: italic; font-size: 14px;">English translation</summary>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
Using this pattern we calculated the number of pests for each of the seven weeks. As a separate line we added fluctuations of the same strength as in previous years.
</p>

</details>
<hr>

<h3 style="font-size: 20px;" id="step6">6. Врожай і дохід</h3>
<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
Те саме зробили для врожаю: подивились, як він змінюється по роках, і продовжили лінію на 2027 рік. Дохід порахували з врожаю за однаковою ціною за кілограм.
</p>

<h3 style="font-size: 20px;" id="step6-eng">6. Harvest and income</h3>
<details>
<summary style="font-style: italic; font-size: 14px;">English translation</summary>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
We did the same for the harvest: we looked at how it changes from year to year and extended the line to 2027. Income was calculated from the harvest at the same price per kilogram.
</p>

</details>

[⬆ До початку сторінки](#top)

<h1 id="table1">Таблиця 1. Кількість шкідників по тижнях</h1>

<img src="result/chart_study2.png" alt="Кількість шкідників по тижнях, study2" width="100%">

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
На першому тижні шкідників майже немає. Хижим кліщам нічого їсти, тому їх теж небагато. Потім шкідники потроху з'являються, а разом із ними з'являється їжа для хижаків. Біологічну обробку ми проводили кожні два тижні. Тому на четвертому тижні видно найвищу точку, а далі кількість шкідників помітно спадає: хижаки встигають із ними впоратися.
</p>

<h1 id="table1-eng">Table 1. Number of pests by week</h1>

<details>
<summary style="font-style: italic; font-size: 14px;">English translation</summary>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
In the first week there are almost no pests. The predatory mites have nothing to eat, so there are few of them too. Then the pests gradually appear, and with them appears food for the predators. We carried out the biological treatment every two weeks. That is why the highest point is visible in the fourth week, and after that the number of pests clearly falls: the predators manage to deal with them.
</p>

</details>
<br>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">Так було в обидва роки:</p>
<ul style="font-size: 16px; line-height: 1.7;">
  <li><b>2025 рік.</b> На першому тижні близько 0,5 особини, на четвертому пік близько 2,5, далі кількість зменшується.</li>
  <li><b>2026 рік.</b> Та сама картина, але рівень набагато нижчий. На піку лише близько 0,7. Шкідників стало менше, бо хижаки працюють на цій території вже кілька сезонів поспіль.</li>
  <li><b>Прогноз на 2027 рік.</b> Форма сезону та сама: тихий початок, пік на четвертому-п'ятому тижні і спад після нього. Але рівень ще нижчий, на піку близько 0,1.</li>
</ul>

<details>
<summary style="font-style: italic; font-size: 14px;">English translation</summary>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">It was the same in both years:</p>
<ul style="font-size: 16px; line-height: 1.7;">
  <li><b>2025.</b> About 0.5 individuals in the first week, a peak of about 2.5 in the fourth, then the number decreases.</li>
  <li><b>2026.</b> The same picture, but the level is much lower. The peak is only about 0.7. There are fewer pests because the predators have been working on this area for several seasons in a row.</li>
  <li><b>Forecast for 2027.</b> The shape of the season is the same: a quiet start, a peak in the fourth or fifth week and a decline after it. But the level is even lower, with a peak of about 0.1.</li>
</ul>

</details>
<br>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
На графіку є ще одна лінія, з коливаннями. Прогноз завжди виходить гладким, а в житті кількість шкідників щоразу трохи стрибає, сьогодні трохи більше, завтра трохи менше. Тому ми додали такі коливання, як були в попередні роки. Це не точне передбачення по кожному тижню, а приклад того, наскільки сезон може відхилятися від прогнозу.
</p>

<details>
<summary style="font-style: italic; font-size: 14px;">English translation</summary>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
There is one more line on the chart, with fluctuations. The forecast always comes out smooth, while in real life the number of pests jumps a little each time, a bit more today, a bit less tomorrow. That is why we added fluctuations like those in previous years. This is not an exact prediction for each week, but an example of how far the season can deviate from the forecast.
</p>

</details>

[⬆ До початку сторінки](#top)

<h1 id="table2">Таблиця 2. Врожай</h1>

<img src="result/chart_harvest_study2.png" alt="Врожай по роках, study2" width="100%">

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
Дослід проводився на ділянці в 2 сотки, тобто приблизно 14 на 14 метрів. У 2025 році зібрали 3020 кг, у 2026 році 3080 кг. За прогнозом, у 2027 році буде близько 3140 кг. Тобто врожай потроху росте з року в рік, і росте він разом зі зменшенням шкідників.
</p>

<h1 id="table2-eng">Table 2. Harvest</h1>

<details>
<summary style="font-style: italic; font-size: 14px;">English translation</summary>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
The experiment was carried out on a plot of 2 sotkas, which is about 14 by 14 meters. In 2025, 3020 kg were harvested, in 2026 3080 kg. According to the forecast, in 2027 there will be about 3140 kg. That is, the harvest grows little by little from year to year, and it grows along with the decrease in pests.
</p>

</details>
<br>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
Це результат лише на двох сотках, тобто на маленькому клаптику. У реальному виробництві площі в десятки й сотні разів більші, тому навіть невеликий приріст на дослідній ділянці там перетворюється на великі додаткові кілограми.
</p>

<details>
<summary style="font-style: italic; font-size: 14px;">English translation</summary>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
This is a result on only two sotkas, a small patch of land. In real production the areas are tens and hundreds of times larger, so even a small gain on the experimental plot turns there into large additional kilograms.
</p>

</details>

[⬆ До початку сторінки](#top)

<h1 id="table3">Таблиця 3. Дохід</h1>

<img src="result/chart_income_study2.png" alt="Дохід по роках, study2" width="100%">

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
Дохід рахується просто: вагу врожаю множимо на ціну за кілограм. За ціни 30 грн/кг дохід становить близько 90 600 грн у 2025 році, 92 400 грн у 2026 році і, за прогнозом, 94 200 грн у 2027 році. Це теж дані лише з двох соток, і чим більша площа, тим помітніший приріст.
</p>

<h1 id="table3-eng">Table 3. Income</h1>

<details>
<summary style="font-style: italic; font-size: 14px;">English translation</summary>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
Income is calculated simply: we multiply the weight of the harvest by the price per kilogram. At a price of 30 UAH/kg the income is about 90,600 UAH in 2025, 92,400 UAH in 2026 and, according to the forecast, 94,200 UAH in 2027. This is also data from only two sotkas, and the larger the area, the more noticeable the gain.
</p>

</details>
<br>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
<b>Важливо:</b> ми прогнозували тільки врожайність, а ціну не прогнозували. Тому ціна за кілограм у всіх роках однакова. Так порівняння чесніше: дохід змінюється лише через врожай, а не через те, що змінилася ціна.
</p>

<details>
<summary style="font-style: italic; font-size: 14px;">English translation</summary>

<p style="text-align: justify; font-size: 16px; line-height: 1.7;">
<b>Important:</b> we forecast only the yield, not the price. That is why the price per kilogram is the same in all years. This makes the comparison fairer: income changes only because of the harvest, not because the price changed.
</p>

</details>

[⬆ До початку сторінки](#top)