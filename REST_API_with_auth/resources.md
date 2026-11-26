users: (id, email, password, role, lists)
{
id: 1,
email: salam@gmail.com,
password: hash_hash,
role: user,
lists: [{
list_id: 1,
list_id: 2
}]
}
{
id: 2,
email: admin@gmail.com,
password: hash_hash,
role: admin,
lists: []
},
{
id: 3,
email: salama@gmail.com,
password: hash_hash,
role: user,
lists: [{
list_id: 3
}]
}

lists: (id, items_id, owner_id, shares_id)
{
id: 1,
item_id: 1,
owner_id: 1,
shares_id: shares_id
}

items: (id, list_id, title, author, status)
{
id: 1,
list_id: 1,
title: Salam,
author: Ramal,
status: {want/reading/done}
}

shares: (id, user_id, list_id, role)
