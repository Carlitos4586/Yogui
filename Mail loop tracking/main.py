"""
Punto de entrada principal para el sistema Mail Loop Tracking.

Este módulo orquesta el proceso completo de:
- Lectura de mensajes con filtros
- Descarga de adjuntos
- Movimiento de correos procesados
- Logging y manejo de errores
"""
import sys
import time
from typing import List, Dict
from outlook.mail_reader import get_messages, get_messages_with_filter
from outlook.attachments import download_attachments, cleanup_old_attachments
from outlook.move_mail import marcar_como_procesado
from outlook.mail_filters_config import get_predefined_filter
from utils.logger_config import setup_logger
from utils.retry_utils import GraphAPIError, MessageProcessingError
from config import get_config_summary

logger = setup_logger("main")

def process_message(message: Dict, process_attachments: bool = True, move_processed: bool = True) -> bool:
    """
    Procesa un mensaje individual.
    
    Args:
        message: Diccionario con datos del mensaje
        process_attachments: Si descargar adjuntos
        move_processed: Si mover el mensaje a carpeta procesados
        
    Returns:
        bool: True si el procesamiento fue exitoso
    """
    message_id = message.get("id")
    subject = message.get("subject", "Sin asunto")
    sender = message.get("from", {}).get("emailAddress", {}).get("address", "Desconocido")
    
    logger.info(f"📧 Procesando mensaje: {subject} de {sender}")
    
    try:
        # Descargar adjuntos si está habilitado
        if process_attachments:
            try:
                downloaded_files = download_attachments(message_id)
                if downloaded_files:
                    logger.info(f"📎 {len(downloaded_files)} adjuntos descargados para: {subject}")
                else:
                    logger.debug(f"📭 Sin adjuntos para: {subject}")
            except Exception as e:
                logger.error(f"❌ Error descargando adjuntos de {subject}: {e}")
                # Continuar procesamiento aunque fallen los adjuntos
        
        # Mover mensaje a carpeta procesados si está habilitado
        if move_processed:
            try:
                from config import MAIL_USER
                from outlook.graph_client import get_authenticated_session
                
                session = get_authenticated_session()
                success = marcar_como_procesado(session, MAIL_USER, message_id)
                
                if success:
                    logger.info(f"✅ Mensaje movido a procesados: {subject}")
                else:
                    logger.warning(f"⚠️ No se pudo mover mensaje: {subject}")
                    
            except Exception as e:
                logger.error(f"❌ Error moviendo mensaje {subject}: {e}")
                # Continuar aunque falle el movimiento
        
        logger.info(f"✅ Mensaje procesado exitosamente: {subject}")
        return True
        
    except Exception as e:
        logger.error(f"❌ Error procesando mensaje {subject}: {e}")
        return False

def process_messages(messages: List[Dict], **kwargs) -> Dict[str, int]:
    """
    Procesa una lista de mensajes y retorna estadísticas.
    
    Args:
        messages: Lista de mensajes a procesar
        **kwargs: Argumentos para process_message
        
    Returns:
        Dict[str, int]: Estadísticas del procesamiento
    """
    logger.info(f"🚀 Iniciando procesamiento de {len(messages)} mensajes")
    
    stats = {
        "total": len(messages),
        "successful": 0,
        "failed": 0,
        "with_attachments": 0
    }
    
    for i, message in enumerate(messages, 1):
        logger.debug(f"Procesando mensaje {i}/{len(messages)}")
        
        try:
            success = process_message(message, **kwargs)
            
            if success:
                stats["successful"] += 1
                
                # Contar mensajes con adjuntos
                attachments = message.get("hasAttachments", False)
                if attachments:
                    stats["with_attachments"] += 1
            else:
                stats["failed"] += 1
                
        except Exception as e:
            logger.error(f"❌ Error inesperado procesando mensaje {i}: {e}")
            stats["failed"] += 1
        
        # Pequeña pausa para no sobrecargar la API
        time.sleep(0.1)
    
    logger.info(f"📊 Procesamiento completado: {stats['successful']} exitosos, {stats['failed']} fallidos")
    return stats

def main(
    top: int = 5,
    use_filters: bool = True,
    filter_name: str = "Mail_Classification",
    process_attachments: bool = True,
    move_processed: bool = True,
    cleanup_attachments: bool = False
) -> Dict[str, int]:
    """
    Función principal que orquesta todo el proceso.
    
    Args:
        top: Número máximo de mensajes a procesar
        use_filters: Si usar filtros predefinidos
        filter_name: Nombre del filtro a usar
        process_attachments: Si descargar adjuntos
        move_processed: Si mover mensajes procesados
        cleanup_attachments: Si limpiar adjuntos antiguos
        
    Returns:
        Dict[str, int]: Estadísticas del procesamiento
    """
    logger.info("🎯 Inicio del proceso de revisión de correo")
    
    try:
        # Mostrar configuración actual
        config_summary = get_config_summary()
        logger.info(f"⚙️ Configuración: {config_summary['mail_user']}")
        
        # Limpiar adjuntos antiguos si está habilitado
        if cleanup_attachments:
            deleted_count = cleanup_old_attachments(max_age_days=30)
            if deleted_count > 0:
                logger.info(f"🧹 {deleted_count} adjuntos antiguos eliminados")
        
        # Obtener mensajes
        if use_filters:
            logger.info(f"🔍 Usando filtro: {filter_name}")
            try:
                message_filter = get_predefined_filter(filter_name)
                messages = get_messages_with_filter(top=top, message_filter=message_filter)
            except ValueError as e:
                logger.error(f"❌ Filtro '{filter_name}' no encontrado: {e}")
                return {"error": 1}
        else:
            logger.info(f"📥 Obteniendo últimos {top} mensajes sin filtros")
            messages = get_messages(top=top)
        
        if not messages:
            logger.warning("⚠️ No se encontraron mensajes para procesar")
            return {"total": 0, "successful": 0, "failed": 0, "with_attachments": 0}
        
        logger.info(f"📨 {len(messages)} mensajes obtenidos para procesamiento")
        
        # Procesar mensajes
        stats = process_messages(
            messages,
            process_attachments=process_attachments,
            move_processed=move_processed
        )
        
        logger.info("✅ Proceso completado correctamente")
        return stats
        
    except GraphAPIError as e:
        logger.error(f"❌ Error de Microsoft Graph API: {e}")
        return {"error": 1, "api_error": str(e)}
    except MessageProcessingError as e:
        logger.error(f"❌ Error de procesamiento de mensajes: {e}")
        return {"error": 1, "processing_error": str(e)}
    except Exception as e:
        logger.exception("❌ Fallo crítico durante la ejecución del proceso principal")
        return {"error": 1, "unexpected_error": str(e)}

def run_with_config(config: Dict) -> Dict[str, int]:
    """
    Ejecuta el proceso principal con configuración específica.
    
    Args:
        config: Diccionario con configuración del proceso
        
    Returns:
        Dict[str, int]: Estadísticas del procesamiento
    """
    return main(**config)

if __name__ == "__main__":
    # Configuración por defecto
    default_config = {
        "top": 10,
        "use_filters": True,
        "filter_name": "Mail_Classification",
        "process_attachments": True,
        "move_processed": True,
        "cleanup_attachments": False
    }
    
    # Ejecutar con configuración por defecto
    result = main(**default_config)
    
    # Mostrar resultado final
    if "error" in result:
        logger.error("❌ Proceso terminado con errores")
        sys.exit(1)
    else:
        logger.info(f"🎉 Proceso completado exitosamente: {result}")
        sys.exit(0)
