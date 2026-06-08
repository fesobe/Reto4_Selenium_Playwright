Feature: Compra de productos en Demoblaze
  Como usuario de la tienda Demoblaze
  Quiero agregar productos al carrito
  Para validar que el flujo de compra funciona correctamente

  Background:
    Given que estoy en la pagina del producto "Nexus 6"

  Scenario: Agregar Nexus 6 desde el catalogo al carrito
    Given que estoy en el catalogo de productos
    When hago clic en el producto "Nexus 6"
    And agrego el producto al carrito

  Scenario: Comprar el celular Nexus 6 exitosamente
    Given que estoy en el carrito de compras
    When hago clic en el boton Place Order
    And completo el formulario de compra
    And presionar el boton de compra Purchase
