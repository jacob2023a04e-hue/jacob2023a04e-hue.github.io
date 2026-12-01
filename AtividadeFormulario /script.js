const form = document.querySelector("#Inscrição")
const nome = document.querySelector("#nome")
const email = document.querySelector("#email")
const senha = document.querySelector("#senha")
const aceito = document.querySelector("#aceito")
const aviso = document.querySelector("#aviso")

form.addEventListener("submit", (evento) => {
    evento.preventDefault(); //impede o carregamento
    //as validações entram aqui (TODO 2)
    if (nome.value.trim() === "") {
        aviso.textContent = "Informe seu nome"
    }
    else if (!email.value.includes("@")) {
        aviso.textContent = "Email inválido"
    }
    else if(senha.value.length < 6 ) {
        aviso.textContent = "A senha precisa de 6 caracteres."
    }
    else if(aceito.checked === false) {
     aviso.textContent = "Você precisa aceitar os termos."   
    }
    else {
        aviso.textContent = "Inscrição feita, " + nome.value + "!";
    }
})
