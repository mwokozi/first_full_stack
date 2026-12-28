interface User { id: number; name: string } // shape of the API's JSON

const list = document.querySelector<HTMLUListElement>("#users")!; // ! means "it exists"
const form = document.querySelector<HTMLFormElement>("form")!; // typed form

async function loadUsers(): Promise<void> { // async, returns nothing
  const response = await fetch("/users"); // GET /users
  const users: User[] = await response.json(); // trusted, not checked at runtime
  list.replaceChildren(); // clear the list
  for (const user of users) { // each is a User
    const item = document.createElement("li"); // list item
    item.textContent = user.name; // typos like user.nmae fail to compile
    const button = document.createElement("button"); // delete button
    button.textContent = "Delete"; // label
    button.addEventListener("click", async () => { // on click
      await fetch(`/users/${user.id}`, { method: "DELETE" }); // delete by ID
      await loadUsers(); // re-render
    }); // end of listener
    item.append(button); // add the button
    list.append(item); // add the item
  } // end of loop
} // end of function

form.addEventListener("submit", async (event) => { // on submit
  event.preventDefault(); // no page reload
  await fetch("/users", { method: "POST", body: new FormData(form) }); // create
  form.reset(); // clear the inputs
  await loadUsers(); // re-render
}); // end of listener

loadUsers(); // initial load
