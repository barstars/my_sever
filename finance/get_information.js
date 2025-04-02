async function getCategoryes(){
    let api = "111:d9q873dh8q898";
    const response = await fetch(`http://127.0.0.1:5000/finance/api/${api}/`, {
        "headers":{
            "Content-Type": "application/json",
        }
    });
    window.CATEGORY_JSON = await response.json();
    CategorySet();
}