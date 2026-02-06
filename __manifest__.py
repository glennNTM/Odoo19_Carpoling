# -*- coding: utf-8 -*-

{
    "name": "Carpooling application",
    "summary": "Gestion de covoiturage",
    "description": "Module to help you to organize the traject with your employees. Make your life easier !",
    "version": "1.0",
    "author": "Glenn NTOUTOUME",
    "license": "LGPL-3",
    "category": "Customisations",
    "depends": ["base", "sale"],
    "data": [

        "views/carpooling_menus.xml",
        "views/carpooling_views.xml",


        "security/ir.model.access.csv",
    ],
    "installable": True,
    "application": True,
}