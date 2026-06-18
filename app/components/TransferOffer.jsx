import {useState} from "react";


const API = "http://127.0.0.1:8000";



export default function TransferOffer({
player
}){


const [amount,setAmount]=useState("");

const [result,setResult]=useState(null);



const sendOffer=async()=>{


try{


const res = await fetch(

`${API}/transfer/offer`,

{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({

player:player.handle,

offer:Number(amount)

})

}

);



const data=await res.json();


setResult(data);


}catch(err){

console.error(err);

}


};




return (

<div className="bg-zinc-900 rounded-xl p-5 mt-6">


<h2 className="text-xl font-bold mb-4">
Transfer Offer
</h2>




<input

className="bg-zinc-800 px-4 py-3 rounded w-full"

placeholder="Offer amount"

value={amount}

onChange={
e=>setAmount(e.target.value)
}

/>





<button

onClick={sendOffer}

className="bg-red-600 px-5 py-3 rounded mt-4"

>

Send Offer

</button>






{result && (

<div className="mt-5 bg-zinc-800 p-4 rounded">


{result.message}



</div>

)}



</div>

);


}