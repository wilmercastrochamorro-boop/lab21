//Insertar vario documentos
db.Estudiante.insertMany([
  {"nombre":"Juan", "edad":16, "ciudad":"Barranquilla"},
  {"nombre":"Jose", "edad":18, "ciudad":"Bogota"},
  {"nombre":"Pedro", "edad":21, "ciudad":"Cali"},
  {"nombre":"Luis", "edad":19, "ciudad":"Barranquilla"},
  {"nombre":"Esteban", "edad":24, "ciudad":"Cali"}
  ])
// Consulta los documentos de la coleccion
db.Estudiante.find()
  
//Insertar un solo documento  
db.Estudiante.insertOne(
  {"nombre":"Alejandro", "edad":27, "ciudad":"Barranquilla"}
    )
//  db.Estudiante.find()

//consultar Estudiante que se encuentren en Barranquilla
//db.Estudiante.find({"ciudad":"Bogota"})

//Estudiantes que sean mayores de 20 años
db.Estudiante.find({"edad":{"$gt":20}})

//Eliminar del documento un estudiante
db.Estudiante.deleteOne({"nombre":"Juan"})

//ACtualizacion del documento de un estudiante
db.Estudiante.deleteOne({"nombre":"Juan"})

//Actualizar o ingresar un nuevo campo
db.Estudiante.updateOne(
  {"nombre":"Jose"}, {"$set": {"carrera": "Contaduria"}}
  )
  
//Actualizar un dato
db.Estudiante.updateOne(
  {"nombre":"Jose"}, {"$set": {"edad": 20}}
  )
  
  db.Estudiante.find()