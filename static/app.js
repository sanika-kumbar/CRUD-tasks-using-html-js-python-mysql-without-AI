const form = document.querySelector("#user-form");
const usersList = document.querySelector("#users-list");
const statusMessage = document.querySelector("#status-message");
const submitButton = document.querySelector("#submit-button");
const cancelButton = document.querySelector("#cancel-button");
const refreshButton = document.querySelector("#refresh-button");

let editingUserId = null;
let users = [];

async function request(url, options = {}) {
  const response = await fetch(url, {
    ...options,
    headers: { "Content-Type": "application/json", ...options.headers },
  });
  const result = await response.json().catch(() => ({}));
  if (!response.ok) {
    const detail = result.detail;
    throw new Error(Array.isArray(detail) ? detail.map((item) => item.msg).join(", ") : detail || "Request failed.");
  }
  return result;
}

function showStatus(message, isError = false) {
  statusMessage.textContent = message;
  statusMessage.classList.toggle("error", isError);
}

function resetForm() {
  form.reset();
  editingUserId = null;
  submitButton.textContent = "Add user";
  cancelButton.classList.add("hidden");
  document.querySelector("#password").required = true;
  document.querySelector("#password").placeholder = "";
  document.querySelector("#form-title").textContent = "Add a user";
}

function renderUsers() {
  usersList.replaceChildren();
  if (users.length === 0) {
    const row = document.createElement("tr");
    const cell = document.createElement("td");
    cell.colSpan = 3;
    cell.className = "empty-state";
    cell.textContent = "No users yet. Add the first user with the form.";
    row.append(cell);
    usersList.append(row);
    return;
  }

  for (const user of users) {
    const row = document.createElement("tr");
    const nameCell = document.createElement("td");
    nameCell.textContent = `${user.firstname} ${user.lastname}`;
    const emailCell = document.createElement("td");
    emailCell.textContent = user.emailid;
    const actionCell = document.createElement("td");
    const actions = document.createElement("div");
    actions.className = "row-actions";

    const editButton = document.createElement("button");
    editButton.type = "button";
    editButton.className = "button button-secondary row-button";
    editButton.dataset.action = "edit";
    editButton.dataset.id = user.id;
    editButton.textContent = "Edit";

    const deleteButton = document.createElement("button");
    deleteButton.type = "button";
    deleteButton.className = "button row-button delete-button";
    deleteButton.dataset.action = "delete";
    deleteButton.dataset.id = user.id;
    deleteButton.textContent = "Delete";

    actions.append(editButton, deleteButton);
    actionCell.append(actions);
    row.append(nameCell, emailCell, actionCell);
    usersList.append(row);
  }
}

async function loadUsers() {
  usersList.innerHTML = '<tr><td class="empty-state" colspan="3">Loading users…</td></tr>';
  try {
    users = await request("/api/users");
    renderUsers();
  } catch (error) {
    usersList.replaceChildren();
    const row = document.createElement("tr");
    const cell = document.createElement("td");
    cell.colSpan = 3;
    cell.className = "empty-state";
    cell.textContent = "Could not load users. Check the API and database connection.";
    row.append(cell);
    usersList.append(row);
    showStatus(error.message, true);
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const data = Object.fromEntries(new FormData(form).entries());
  const url = editingUserId === null ? "/api/users" : `/api/users/${editingUserId}`;
  const method = editingUserId === null ? "POST" : "PUT";
  submitButton.disabled = true;
  showStatus("");

  try {
    await request(url, { method, body: JSON.stringify(data) });
    showStatus(editingUserId === null ? "User added." : "User updated.");
    resetForm();
    await loadUsers();
  } catch (error) {
    showStatus(error.message, true);
  } finally {
    submitButton.disabled = false;
  }
});

usersList.addEventListener("click", async (event) => {
  const button = event.target.closest("button[data-action]");
  if (!button) return;
  const user = users.find((item) => String(item.id) === button.dataset.id);
  if (!user) return;

  if (button.dataset.action === "edit") {
    editingUserId = user.id;
    form.elements.firstname.value = user.firstname;
    form.elements.lastname.value = user.lastname;
    form.elements.emailid.value = user.emailid;
    form.elements.password.value = "";
    form.elements.password.required = true;
    form.elements.password.placeholder = "Enter a new password to update it";
    submitButton.textContent = "Save changes";
    cancelButton.classList.remove("hidden");
    document.querySelector("#form-title").textContent = "Edit user";
    showStatus("Enter a new password to replace the current one.");
    document.querySelector("#firstname").focus();
    return;
  }

  if (button.dataset.action === "delete" && window.confirm(`Delete ${user.firstname} ${user.lastname}?`)) {
    button.disabled = true;
    try {
      await request(`/api/users/${user.id}`, { method: "DELETE" });
      if (editingUserId === user.id) resetForm();
      showStatus("User deleted.");
      await loadUsers();
    } catch (error) {
      showStatus(error.message, true);
      button.disabled = false;
    }
  }
});

cancelButton.addEventListener("click", () => {
  resetForm();
  showStatus("");
});

refreshButton.addEventListener("click", loadUsers);
loadUsers();
