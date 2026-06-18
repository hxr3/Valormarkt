import {
  useEffect,
  useState
} from "react";


import {
  useParams
} from "react-router-dom";


import ContractCard from "../components/ContractCard";

import TransferOffer from "../components/TransferOffer";

import FormCard from "../components/FormCard";



const API = "http://localhost:8000";



export default function PlayerProfile(){


  const {
    name
  } = useParams();



  const [player,setPlayer] = useState(null);

  const [contract,setContract] = useState(null);

  const [analytics,setAnalytics] = useState(null);



  useEffect(()=>{

    loadPlayer();

    loadContract();

    loadAnalytics();

  },[]);





  const loadPlayer = async()=>{


    try{


      const res = await fetch(

        `${API}/player/${encodeURIComponent(name)}`

      );


      const data = await res.json();


      setPlayer(data);


    }catch(err){

      console.error(err);

    }


  };








  const loadContract = async()=>{


    try{


      const res = await fetch(

        `${API}/player/${encodeURIComponent(name)}/contract`

      );


      const data = await res.json();


      setContract(data);



    }catch(err){


      console.log(err);


    }


  };








  const loadAnalytics = async()=>{


    try{


      const res = await fetch(

        `${API}/player/${encodeURIComponent(name)}/analytics`

      );


      const data = await res.json();


      setAnalytics(data);



    }catch(err){


      console.log(err);


    }


  };








  if(!player){


    return (

      <p className="text-white">

        Loading...

      </p>

    );


  }






  return (


    <div className="min-h-screen bg-zinc-950 text-white p-8">





      <h1 className="text-5xl font-black">

        {player.handle}

      </h1>





      <div className="bg-zinc-900 rounded-xl p-6 mt-6">





        <p>

          Real Name:

          <span className="ml-2 text-zinc-300">

            {player.real_name}

          </span>

        </p>





        <p className="mt-2">

          Team:

          <span className="ml-2 text-zinc-300">

            {player.team}

          </span>

        </p>





        <p className="mt-2">

          Country:

          <span className="ml-2 text-zinc-300">

            {player.country}

          </span>

        </p>







        <div className="text-green-400 text-3xl font-bold mt-6">


          $

          {player.Value?.market_value?.toLocaleString()}


        </div>







        <h2 className="font-bold mt-6">

          Agents

        </h2>






        <div className="flex gap-2 flex-wrap mt-3">



          {player.roles?.agents?.map(agent=>(


            <span

              key={agent.agent}

              className="bg-zinc-800 px-3 py-1 rounded-lg"

            >

              {agent.agent}

            </span>



          ))}



        </div>







        <h2 className="font-bold mt-6">

          Roles

        </h2>






        <div className="flex gap-2 flex-wrap mt-3">



          {player.roles?.roles?.map(role=>(


            <span

              key={role}

              className="bg-blue-500/20 text-blue-400 px-3 py-1 rounded-lg"

            >

              {role}

            </span>



          ))}



        </div>






      </div>








      <FormCard

        form={analytics?.form}

      />








      <ContractCard

        contract={contract}

      />








      <TransferOffer

        player={player}

      />






    </div>


  );


}