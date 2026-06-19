"use client";

import { useState, useEffect } from "react";
import Link from "next/link";


const API = "http://127.0.0.1:8000";


type SearchResult = {

  id?: number;

  type?: string;

  handle?: string;

  name?: string;

  real_name?: string;

  team?: string;

  country?: string;

};




export default function PlayerSearch() {


  const [query,setQuery] = useState("");

  const [results,setResults] = useState<SearchResult[]>([]);

  const [loading,setLoading] = useState(false);




  async function search(value:string){


    if(value.length < 2){

      setResults([]);

      return;

    }



    try{


      setLoading(true);



      const res = await fetch(

        `${API}/search/${encodeURIComponent(value)}`

      );



      const data = await res.json();



      setResults(data);



    }catch(err){


      console.error(
        "Search error:",
        err
      );


    }finally{


      setLoading(false);


    }


  }







  useEffect(()=>{


    const timer = setTimeout(()=>{


      search(query);


    },300);



    return ()=>clearTimeout(timer);



  },[query]);








  return (


    <div className="relative">



      <input


        value={query}


        onChange={(e)=>setQuery(e.target.value)}


        placeholder="Search players or teams..."


        className="
        w-full
        bg-zinc-950
        border
        border-zinc-800
        rounded-lg
        p-4
        text-white
        outline-none
        "


      />




      {loading && (


        <p className="text-xs text-zinc-500 mt-2">

          Searching...

        </p>


      )}






      {results.length > 0 && (



        <div className="

        absolute

        z-50

        mt-2

        w-full

        bg-zinc-900

        border

        border-zinc-800

        rounded-xl

        overflow-hidden

        ">



          {results.map((item)=> (



            <Link



              key={`${item.type}-${item.id}`}



              href={

                item.type === "team"

                ? `/team/${encodeURIComponent(item.name || "")}`

                : `/player/${encodeURIComponent(item.handle || "")}`

              }



            >



              <div


                className="

                px-4

                py-3

                hover:bg-zinc-800

                cursor-pointer

                flex

                justify-between

                items-center

                "



              >




                <div>



                  <div className="flex items-center gap-2">


                    <span className="

                    text-[10px]

                    font-bold

                    text-red-400

                    uppercase

                    ">


                      {item.type}


                    </span>




                    <p className="font-bold text-sm">


                      {

                      item.type === "team"

                      ? item.name

                      : item.handle

                      }


                    </p>


                  </div>





                  <p className="text-xs text-zinc-500">


                    {

                    item.type === "player"

                    ? item.real_name

                    : item.country

                    }


                  </p>



                </div>





                {item.type === "player" && (


                  <p className="text-xs text-zinc-400">


                    {item.team || "Free Agent"}


                  </p>


                )}





              </div>



            </Link>



          ))}




        </div>



      )}



    </div>


  );

}