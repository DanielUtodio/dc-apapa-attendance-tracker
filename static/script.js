            const add_btn = document.getElementById("add_new")
            const main = document.getElementById("main")
            const overlay = document.getElementById("overlay")
            const regForm = document.querySelector("#reg_form")


            const show_modal = () => {
                // main.appendChild(overlay)
                overlay.classList.remove("hidden")
                overlay.style.display = "block"
            }
            const hide_modal = () => {
                overlay.classList.add("hidden")
                overlay.style.display = "none"
            }
            
            regForm.addEventListener('submit', (e) => {
                e.preventDefault()
                const formData = new FormData(regForm);

                const registrationDetails = {
                fullName: formData.get("full_name"),
                phone: formData.get("phone_number"),
                address: formData.get("address"),
                gender: formData.get("gender"),
                maritalStatus: formData.get("marital_status")
                };

                
                    fetch("/create_member", {
                    method: 'POST',
                    headers: {
                        "Content-Type": 'application/json'
                    },
                    body: JSON.stringify(registrationDetails)
                    
                }).then(res => res.json())
                .then(data => {
                    console.log(data)
                    hide_modal()
                    window.location.reload()
                })
                .catch(err => {
                    console.error(err)
                }).finally(()=> {
                    console.log("finished")
                })
                
            })