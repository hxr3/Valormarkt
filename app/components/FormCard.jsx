export default function FormCard({
form
}){


if(!form)
return null;



return (

<div className="bg-zinc-900 rounded-xl p-5 mt-6">


<h2 className="text-xl font-bold">

Recent Form

</h2>




<div className="text-4xl text-green-400 font-bold mt-3">

{form.form_score}

</div>



<div className="mt-3">


<p>
Win Rate:
{form.winrate}%
</p>


<p>
Average Rating:
{form.avg_rating}
</p>



<p>
Trend:
{form.trend}
</p>


</div>


</div>

);


}