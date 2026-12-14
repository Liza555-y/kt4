db.getSiblingDB("nanoedu").mytable.find({"district.name": "Центральный"}, {_id: 0, city: 1}).sort({city: 1}).forEach(doc => print(doc.city));
