/* 
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */


$ ( '.capa-data' ) . ocultar ( ) ;
$ ( '.container-data' ) . ocultar ( ) ;
$ ( '#loadPhoto' ) . ocultar ( ) ;

$ ( '.container-data' ) . css ( {
    
    abajo : '-450px'
    
} ) ;


$ ( '.request' ) . on ( 'clic' ,  función ( ) {
    
        $ ( '.capa-data' ) . fadeIn ( ) ;

        $ ( '.container-data' ) . mostrar ( ) ;

        $ ( '.container-data' ) . animar ( {

            abajo : '0px'

        } ) ;
} )

$ ( '.capa-data' ) . on ( 'clic' ,  función ( ) {
    
    $ ( esto ) . fadeOut ( ) ;
    
     $ ( '.container-data' ) . animar ( {

            abajo : '-450px'

        } ) ;
    
    
} ) ;


$ ( '.perfil-foto' ) . on ( 'clic' ,  función ( ) {
    $ ( '#loadPhoto' ) . haga clic en ( ) ;
} )



$ ( función ( )  {
  $ ( '#loadPhoto' ) . cambiar ( función ( e )  {
      addImage ( e ) ; 
     } ) ;

     function  addImage ( e ) {
      var  archivo  =  e . objetivo . archivos [ 0 ] ,
      imageType  =  / imagen. * / ;
    
      if  ( ! file . type . match ( imageType ) )
       volver ;
  
      var  reader  =  new  FileReader ( ) ;
      lector . onload  =  fileOnload ;
      lector . readAsDataURL ( archivo ) ;
     }
  
     function  fileOnload ( e )  {
      var  resultado = e . objetivo . resultado ;
      $ ( '#photoSelect' ) . attr ( "src" , resultado ) ;
     }
    } ) ;